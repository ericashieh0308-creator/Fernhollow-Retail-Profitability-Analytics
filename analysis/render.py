"""Run as python -m analysis.render from the repository root."""
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.utils import simpleSplit
from analysis import results as r

navy, ink, ivory, teal = "#122B42", "#334451", "#FBFAF5", "#14756F"
mpl.rcParams.update({"font.family":"DejaVu Sans", "text.color":ink,
                     "svg.fonttype":"none", "svg.hashsalt":"fern", "text.parse_math":False})
folder = r.root / "visualizations"
segments = ["0   Lower risk", "1   Loyal", "2   High return"]
source = "Holiday_Simulation.xlsx  /  "
def panel(title):
    fig = plt.figure(figsize=(10, 3.55), facecolor=ivory)
    fig.text(.04,.85,title,fontsize=19,weight="bold",color=navy)
    return fig

def export(fig, name, ref):
    fig.text(.04,.05,ref,fontsize=10)
    for ext in ("png","svg"):
        fig.savefig(folder / f"{name}.{ext}", dpi=220, metadata={"Date":None} if ext=="svg" else {})
    plt.close(fig)

def bars(name,title,labels,values,fmt,ref,accent):
    fig = panel(title)
    ax = fig.add_axes([.26,.16,.69,.6])
    ax.axis("off")
    limit = max(map(abs,values))
    ax.set_xlim(min(0,min(values)*1.65),limit*1.36)
    ax.set_ylim(len(values)-.5,-.5)
    ax.axvline(0,color="#A0AEB4",lw=1)
    for i,(label,v) in enumerate(zip(labels,values)):
        color = teal if i in accent else navy
        ax.barh(i,v,.47,color=color)
        ax.text(-.035,i,label,transform=ax.get_yaxis_transform(),ha="right",va="center",fontsize=13)
        offset = limit*.035 if v >= 0 else -limit*.035
        ax.text(v+offset,i,fmt(v),ha="left" if v>=0 else "right",
                va="center",fontsize=13,color=color,weight="bold")
    export(fig,name,ref)

bars("population","Customers by segment",segments,r.customers,"{:,}".format,
     "Holiday Plan Presentation  /  slide 7     •     Unique customers in the scoring population",[2])
bars("risk","Expected item return rate",segments,r.risk,"{:.2%}".format,source+"Group checks, rows 13–15",[2])
fig = panel("Share of scored items and expected returns")
for i,label in enumerate(segments):
    y = .64-i*.195
    fig.text(.04,y,label,fontsize=13)
    for j,(series,color) in enumerate([(r.item_share,navy),(r.return_share,teal)]):
        v = series[i]
        pos = y+.035-j*.078
        fig.add_artist(plt.Rectangle((.26,pos),v*1.12,.055,color=color))
        fig.text(.275+v*1.12,pos,f"{v:.1%}",fontsize=11,color=color)
fig.text(.67,.75,"Items",color=navy,weight="bold")
fig.text(.75,.75,"Expected returns",color=teal,weight="bold")
export(fig,"shares",source+"Group checks  /  Expected returns weighted by item count")
ref = source+"Trials & Results  /  Projected means across 1,000 paired trials"
bars("policy","Projected net contribution  /  USD",["No action","Blanket 10% off","Size reminder"],
     r.nc[:3],"${:,.0f}".format,ref,[2])
bars("rates","Projected returns per shipped item",["No action","Size reminder"],
     [r.rates[0],r.rates[2]],"{:.2%}".format,ref,[1])
bars("stress","Projected contribution change vs. no action",["Blanket","Blanket (CFO)","Reminder","Reminder (CFO)"],
     [r.gain[i] for i in [1,4,2,3]],lambda x: ("+" if x>0 else "−")+f"${abs(x)/1e6:.3f}M",ref,[2,3])
fig = panel("Post-holiday promotion strategy")
for i,row in enumerate([("SEGMENT","PROPOSED ACTION","DECISION CRITERION"),
    (segments[0],"Test a 10% code","Lift covers discount and returns"),
    (segments[1],"Test free shipping at $50","Lift covers extra freight"),
    (segments[2],"Keep standard terms","Avoid added return exposure")]):
    for x,s in zip([.04,.29,.61],row):
        fig.text(x,.67-i*.155,s,fontsize=11 if not i else 12,color=teal if not i else navy,
                 weight="bold" if not i else "normal")
export(fig,"strategy","Holiday Plan Presentation  /  slides 8 and 15     •     Proposed tests, no realized results")

pdf = Canvas(str(r.root/"reports"/"Executive_Brief.pdf"), invariant=1)
pdf.setPageSize((612,792))
pdf.setTitle("Fernhollow | Retail Profitability & Customer Intelligence")
def line(x,y,s,size=11,color=ink,bold=False):
    font = "Helvetica-Bold" if bold else "Helvetica"
    assert x+pdf.stringWidth(s,font,size) <= 585, s
    pdf.setFillColor(color)
    pdf.setFont(font,size)
    pdf.drawString(x,y,s)

def paragraph(y,s):
    for part in simpleSplit(s,"Helvetica",12,522):
        line(44,y,part,12)
        y -= 17
    return y

def page(number,section,title,intro,charts,heading,body):
    pdf.setFillColor(navy)
    pdf.rect(0,642,612,150,fill=1,stroke=0)
    line(44,752,"FERNHOLLOW    /    "+section,11,ivory,True)
    line(44,706,title,25,ivory,True)
    line(44,668,"Retail Profitability & Customer Intelligence    /    New York University",12,ivory)
    assert paragraph(610,intro)>545
    for i,name in enumerate(charts):
        pdf.drawImage(str(folder/(name+".png")),44,357-196*i,524,186)
    y = 136 if len(charts)==2 else 320
    line(44,y,heading,14,teal,True)
    assert paragraph(y-22,body)>38
    line(44,24,"NYU   /   Advanced Business Analytics     •     Academic projections     •     Team case study",9)
    line(540,24,f"0{number} / 04",9,teal,True)
    pdf.showPage()

page(1,"DECISION BRIEF","A size reminder could add $334,365",
     "For a one-million-item holiday plan, target the 300,000 items with the highest size-return risk. The model projects a 0.99 percentage point decline in returns while protecting margin on purchases customers would already make.",
     ["policy","rates"],"Why the revenue leader loses",
     "Blanket discounting adds $4.12M in retained revenue but reduces contribution by $1.12M. Existing buyers receive discounts, and incremental items carry five additional points of return risk. The reminder costs $0.05 per targeted item.")
page(2,"CUSTOMER INTELLIGENCE","Return exposure is concentrated",
     "The team used 150,000 historical items and scored 500,000 holiday items across 253,844 customers. K-means grouped customers by prior orders, return history, spending, discounts and tenure. The chart below counts customers once.",
     ["population","shares"],"Use different signals for different decisions",
     "Expected item return rates rise from 23.54% to 27.97% to 40.60% across segments 0 to 2. Use segment membership to design offers and item-level size risk to select reminders. A single segment rule would miss risky items in the other groups.")
page(3,"CFO REVIEW","The downside depends on the offer",
     "The CFO case sets promotional lift to its minimum and assumes 30% / 40% / 55% customer loss among would-be returners under final sale. The reminder uses neither lever. Its modeled benefit stays unchanged.",
     ["stress","risk"],"Read the tail alongside the average",
     "Across 1,000 paired trials, the reminder's fifth-percentile gain was about $169,000. No trial lost contribution, but 24 exceeded the 28.18% return ceiling. Fixed demand mix and fitted probabilities limit what this test can establish.")
page(4,"IMPLEMENTATION PLAN","Measure before expanding",
     "Reserve a random 10% holdout. Review cancellations, size returns and contribution per eligible item weekly. Pause expansion above a projected 28.18% return rate or below zero incremental contribution. Reassess after January 31.",
     ["strategy"],"Ya-Cheng Hsieh (Erica)  /  Customer analytics",
     "Erica aggregated customer histories, ran K-means in RapidMiner, profiled behavior and loyalty tiers, mapped customers to segments and recommended offers. Her outputs informed the team's simulation. Other team members led prediction, text analysis and financial modeling.\n\nThis NYU course case has no documented commercial rollout. Original item data, mapping and modeling processes are unavailable here. The analysis checks saved Excel trials and the final team report and slides. The team disclosed Codex and Claude assistance. This portfolio was prepared with AI assistance.")
pdf.save()
