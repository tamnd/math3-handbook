---
title: Tập nghiệm
source: content/S11-expressions-and-equations/05-balance/03-solution-sets.md
source_hash: "56c9d6fd"
translator: agent
reviewed_by: ""
---

Những số nào thỏa mãn $x^2 = 9$? Số $3$ thỏa mãn, vì $3 \cdot 3 = 9$. Nếu bạn dừng ở đó, bạn sẽ bỏ sót một nghiệm. @fig:bal-square-table liệt kê bình phương của các số nguyên từ $-4$ đến $4$. Giá trị $9$ xuất hiện hai lần: tại $x = 3$ và tại $x = -3$, vì $(-3) \cdot (-3) = 9$.

::: figure fig:bal-square-table {fig=s11-bal-square-table width=0.75}
Bình phương của các số từ $-4$ đến $4$. Hai cột có khung là các số có bình phương bằng $9$: $-3$ và $3$.
:::

Một phương trình có thể có một nghiệm, hai nghiệm, nhiều hơn nữa, hoặc không có nghiệm nào. Giải một phương trình là tìm tất cả các nghiệm, nên ta cần một tên gọi cho toàn bộ các nghiệm đó.

## Tập hợp tất cả các nghiệm

::: definition def:bal-solution-set (Tập nghiệm)
**Tập nghiệm** của một phương trình là tập hợp tất cả các nghiệm của nó. Ta viết một tập hợp bằng cách đặt danh sách các phần tử của nó trong dấu ngoặc nhọn.
:::

::: lean def:bal-solution-set
:::

Tập nghiệm của $2x + 1 = 7$ là $\{3\}$, một tập hợp có một phần tử. Tập nghiệm của $x^2 = 9$ là $\{-3, 3\}$. Thứ tự các phần tử trong dấu ngoặc nhọn không quan trọng, nên $\{3, -3\}$ là cùng một tập hợp.

Một tập hợp cũng có thể không có phần tử nào. Ta gọi nó là tập rỗng và viết là $\{\ \}$, một cặp dấu ngoặc nhọn không có gì bên trong. @fig:bal-sets đánh dấu bốn tập nghiệm trên các trục số.

::: figure fig:bal-sets {fig=s11-bal-sets width=0.9}
Tập nghiệm của bốn phương trình. Các chấm đánh dấu các nghiệm. Trục số của $x + 1 = x$ không có chấm nào. Trục số của $x + x = 2x$ được đánh dấu từ đầu đến cuối, vì mọi số đều là nghiệm.
:::

::: example ex:bal-four-sets (Bốn loại tập nghiệm)
Bước 1. $x + 2 = 5$. Số $3$ là một nghiệm, và với mọi số khác thì vế trái không bằng $5$. Tập nghiệm là $\{3\}$.

Bước 2. $x^2 = 9$. Các nghiệm là $3$ và $-3$. Tập nghiệm là $\{-3, 3\}$.

Bước 3. $x + 1 = x$. Không số nào là nghiệm. Tập nghiệm là $\{\ \}$.

Bước 4. $x + x = 2x$. Mọi số đều là nghiệm. Tập nghiệm là tập hợp tất cả các số.
:::

Phương trình cuối cùng nói rằng $x + x$ và $2x$ là [[equivalent-expressions|biểu thức tương đương]]. Một phương trình có hai vế là hai biểu thức tương đương thì đúng với mọi số. Bạn sẽ gặp lại những phương trình như vậy ở Chương 12.

## Chứng minh cho các tập nghiệm đặc biệt

Một bảng chỉ thử được một vài số. Để chắc chắn rằng một tập hợp chứa tất cả các nghiệm và không chứa gì khác, ta cần một lý do đúng với mọi số.

::: proposition prop:bal-no-solution (Không số nào thỏa mãn $x + 1 = x$)
Phương trình $x + 1 = x$ có tập nghiệm là $\{\ \}$.
:::

::: proof
Lấy một số $x$ bất kỳ. Vế trái, $x + 1$, lớn hơn vế phải, $x$, đúng $1$ đơn vị. Hai số hơn kém nhau $1$ thì không bằng nhau. Vì vậy câu này sai với mọi số, và không số nào là nghiệm.
:::

::: lean prop:bal-no-solution
:::

@fig:bal-never cho thấy hai vế với một vài số. Hàng bên trái luôn hơn hàng bên phải $1$ đơn vị. Trên cân đĩa, đĩa bên trái luôn có thêm một quả cân, nên nó luôn hạ xuống.

::: figure fig:bal-never {fig=s11-bal-never width=0.75}
Hai vế của $x + 1 = x$. Ở mọi cột, vế trái lớn hơn vế phải $1$ đơn vị, nên không cột nào có hai vế bằng nhau.
:::

::: proposition prop:bal-two-solutions (Các nghiệm của $x^2 = 9$)
Phương trình $x^2 = 9$ có tập nghiệm là $\{-3, 3\}$.
:::

::: proof
Trước hết, $3^2 = 9$ và $(-3)^2 = 9$, nên cả hai số đều là nghiệm. Bây giờ ta chứng tỏ rằng không có nghiệm nào khác. Lấy một số $x$ lớn hơn hoặc bằng $0$. Nếu $x$ lớn hơn $3$ thì $x \cdot x$ lớn hơn $3 \cdot 3 = 9$. Nếu $x$ nhỏ hơn $3$ thì $x \cdot x$ nhỏ hơn $9$. Vậy $3$ là nghiệm duy nhất lớn hơn hoặc bằng $0$. Một số âm $x$ có cùng bình phương với số dương $-x$. Vì vậy nếu số âm $x$ là nghiệm thì $-x$ là một nghiệm dương, và nghiệm đó phải là $3$. Khi đó $x = -3$.
:::

::: lean prop:bal-two-solutions
:::

::: pitfall pit:bal-one-is-enough (Tìm tất cả các nghiệm)
Khi bạn tìm được một nghiệm, công việc chưa chắc đã xong. Phương trình $x^2 = 9$ có hai nghiệm, và $3$ chỉ là một trong hai. Trước khi dừng, hãy tự hỏi: còn số nào khác làm câu này đúng không? Với $x^2 = 9$, hãy thử số âm.
:::

::: pitfall pit:bal-zero-is-not-empty (Vô nghiệm không phải là nghiệm $0$)
Phương trình $x + 1 = x$ không có nghiệm. Tập nghiệm của nó là $\{\ \}$, không có gì bên trong. Tập hợp $\{0\}$ thì khác: nó nói rằng $0$ là một nghiệm. Nhưng $0 + 1 = 1 \ne 0$, nên $0$ không phải là nghiệm. Hãy viết $\{\ \}$ hoặc nói “vô nghiệm”. Đừng viết $x = 0$.
:::

::: check chk:bal-sets
1. Viết tập nghiệm của $x + 4 = 4$.
2. Viết tập nghiệm của $x^2 = 16$.
3. Viết tập nghiệm của $x - 2 = x$.
4. $\{0\}$ có giống $\{\ \}$ không? Hãy giải thích.
:::
