---
title: "Máy Turing, thời gian và các định lý phân cấp"
source: content/D14-computational-complexity/01-time-hierarchy/index.md
source_hash: "d90de585"
translator: agent
reviewed_by: ""
---

Một xâu đối xứng đọc theo hai chiều đều như nhau. @fig:tihi-palindromes cho thấy hai máy kiểm tra cùng một xâu đối xứng gồm mười chữ cái. Máy một băng mang từng chữ cái đi qua phần còn lại của từ. Máy hai băng sao chép từ này rồi so sánh từ với bản sao trong một lượt.

::: figure fig:tihi-palindromes {fig=d14-tihi-palindromes width=0.95}
Vị trí của các đầu đọc theo thời gian, trên xâu đối xứng $0110110110$. Bên trái là đầu đọc của máy một băng Pal trong F5, máy này mất $67$ bước. Bên phải là hai đầu đọc của một máy hai băng, máy này mất $34$ bước. Đường nét liền là đầu đọc của băng thứ nhất, và đường nét đứt là đầu đọc của băng thứ hai.
:::

Với mười chữ cái, máy thứ hai nhanh gấp đôi. Với một triệu chữ cái, máy thứ hai nhanh gấp hơn một trăm nghìn lần. Vậy thời gian của một bài toán phụ thuộc vào loại máy mà ta cho phép dùng. Phụ thuộc nhiều đến đâu? Và nếu ta cố định loại máy, các máy có giải được nhiều bài toán hơn khi có thêm thời gian không?

## Mục tiêu

Sau chương này bạn có thể:

- định nghĩa lớp $\mathrm{DTIME}(T)$, và chứng minh rằng các hệ số hằng số không ảnh hưởng tới lớp này;
- lắp thêm một đồng hồ vào một máy;
- mô phỏng nhiều băng trên hai băng với chi phí là một thừa số lôgarit, với các bước dịch của đầu đọc không phụ thuộc đầu vào;
- chứng minh định lý phân cấp thời gian, và từ đó suy ra rằng $\mathrm{P} \neq \mathrm{EXP}$;
- chứng minh định lý phân cấp cho thời gian không tất định;
- giải thích vì sao các định lý này cần một cận mà máy Turing tính được;
- chuyển một đẳng thức giữa hai lớp lên các cận thời gian lớn hơn.

## Kiến thức cần có

Từ F5 bạn cần máy Turing một băng và máy Turing nhiều băng (Chương 2), bài toán dừng (Chương 6) và lớp $\mathrm{TIME}(t)$ (Chương 14). Từ D12 bạn cần các lớp $\mathrm{P}$ và $\mathrm{NP}$, các bộ kiểm chứng, và các phép quy dẫn trong thời gian đa thức (Chương 11). Một phép đếm dùng bộ đếm nhị phân của D12, Mục 1.4.
