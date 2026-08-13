import matplotlib.pyplot as p
n = input("Name: ")
sn = input("Seat Number: ")
rn = input("Roll Number: ")
pg = input("Program: ")
def card(sem):
    ex = input(f"Exam Header (Sem {sem}): ")
    num = int(input(f"Courses count (Sem {sem}): "))
    data = []
    for _ in range(num):
        c, q = input("Code: "), input("Course: ")
        cr, isa, th, pr = int(input("Credits: ")), int(input("ISA: ")), int(input("TH (SEA): ")), int(input("PR (SEA): "))
        g, gp = input("Grade: "), float(input("Grade Point: "))
        gp_val = int(gp) if gp.is_integer() else gp
        data.append([c, q, cr, isa, f"{th} P" if th else "-", f"{pr} P" if pr else "-", isa + th + pr, g, gp_val])
    ec = sum(x[2] for x in data)
    sg = sum(x[2] * x[8] for x in data) / ec if ec else 0
    st = "Pass" if all(x[7] != 'F' and x[8] > 0 for x in data) else "Fail"
    fig, ax = p.subplots(figsize=(11, 7))
    ax.axis("off")
    ax.add_patch(p.Rectangle((0.01, 0.01), 0.98, 0.98, fill=False, color="black", lw=1.5, transform=ax.transAxes))
    for y in [0.83, 0.77, 0.61, 0.08]:
        ax.plot([0.01, 0.99], [y, y], color="black", lw=1, transform=ax.transAxes)
    ax.text(0.5, 0.94, "Government of Goa", ha="center", va="center", fontsize=11, fontweight="bold", transform=ax.transAxes)
    ax.text(0.5, 0.89, "GOA COLLEGE OF ENGINEERING", ha="center", va="center", fontsize=12, fontweight="bold", transform=ax.transAxes)
    ax.text(0.5, 0.85, "Farmagudi, Ponda, Goa - 403401", ha="center", va="center", fontsize=10, transform=ax.transAxes)
    ax.text(0.5, 0.80, ex, ha="center", va="center", fontsize=11, fontweight="bold", transform=ax.transAxes)
    ax.text(0.03, 0.74, f"Name: {n}", fontsize=10, fontweight="bold", transform=ax.transAxes)
    ax.text(0.03, 0.71, f"Seat Number: {sn}", fontsize=10, fontweight="bold", transform=ax.transAxes)
    ax.text(0.03, 0.68, f"Roll Number: {rn}", fontsize=10, fontweight="bold", transform=ax.transAxes)
    ax.text(0.03, 0.65, f"Program: {pg}", fontsize=10, fontweight="bold", transform=ax.transAxes)
    tb = ax.table(
        cellText=data,
        colLabels=["Code", "Course", "Course\nCredits", "ISA", "TH\n(SEA)", "PR\n(SEA)", "Total", "Grade", "Grade\nPoint"],
        colWidths=[0.12, 0.40, 0.08, 0.06, 0.07, 0.07, 0.06, 0.07, 0.07],
        cellLoc="center", colLoc="center", bbox=[0.01, 0.08, 0.98, 0.53]
    )
    tb.auto_set_font_size(False)
    tb.set_fontsize(8.5)
    for (r, c), cell in tb.get_celld().items():
        cell.set_edgecolor("black")
        cell.set_linewidth(1)
        if r == 0: cell.set_text_props(fontweight="bold")
        elif c == 1:
            cell.get_text().set_ha("left")
            cell.get_text().set_position((0.03, 0.5))
    ax.text(0.03, 0.04, "Entitlement Marks:  -", fontsize=10, fontweight="bold", transform=ax.transAxes)
    ax.text(0.30, 0.04, f"Earned Credits:  {ec}", fontsize=10, fontweight="bold", transform=ax.transAxes)
    ax.text(0.55, 0.04, f"SGPA:  {round(sg, 2)}", fontsize=10, fontweight="bold", transform=ax.transAxes)
    ax.text(0.78, 0.04, f"Status:  {st}", fontsize=10, fontweight="bold", transform=ax.transAxes)
    p.tight_layout()
    p.savefig(f"semester{sem}.png", dpi=200, bbox_inches="tight")
    p.show()
card(3)
card(4)