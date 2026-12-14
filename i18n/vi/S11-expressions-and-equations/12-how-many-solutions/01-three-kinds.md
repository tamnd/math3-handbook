---
title: Ba loại phương trình
source: content/S11-expressions-and-equations/12-how-many-solutions/01-three-kinds.md
source_hash: "1367a441"
translator: agent
reviewed_by: ""
---

Lấy ba phương trình của các tấm thẻ: $2x + 3 = 5$, $2x + 3 = 2x + 5$ và $2(x + 3) = 2x + 6$. Lập một [[table-of-values|bảng giá trị]] cho mỗi vế, như trong @fig:how-tables. Một cột mà hai hàng bằng nhau cho ta một nghiệm.

::: figure fig:how-tables {fig=s11-how-tables width=0.8}
Bảng giá trị của hai vế của mỗi phương trình, với $x = -1$ đến $3$. Các cột được đóng khung là những cột mà hai vế bằng nhau. (a) Một cột bằng nhau. (b) Không cột nào bằng nhau. (c) Mọi cột đều bằng nhau.
:::

Trong bảng (a), hai hàng chỉ bằng nhau tại $x = 1$. Trong bảng (b), hàng dưới luôn lớn hơn hàng trên $2$ đơn vị. Trong bảng (c), hai hàng là cùng một hàng. Một bảng chỉ thử được vài số, nên nó gợi ý đáp số nhưng không chứng minh được. Trong mục này, ta chứng minh mỗi trường hợp với mọi số.

## Một nghiệm và vô nghiệm

Phương trình $2x + 3 = 5$ là một [[linear-equation|phương trình bậc nhất]] thuộc loại quen thuộc. Bớt $3$ ở cả hai vế rồi chia cả hai vế cho $2$:

$$
\begin{aligned} 2x + 3 &= 5 && \text{phương trình} \\ 2x &= 2 && \text{Bước 1: bớt } 3 \text{ ở cả hai vế} \\ x &= 1 && \text{Bước 2: chia cả hai vế cho } 2 \end{aligned}
$$

Mỗi bước giữ nguyên [[solution-set|tập nghiệm]], nên tập nghiệm là $\{1\}$.

Bây giờ hãy thử cùng những phép biến đổi đó với $2x + 3 = 2x + 5$. Bớt $2x$ ở cả hai vế. Ẩn biến mất, và còn lại phương trình $3 = 5$. Câu này sai, và nó không có chữ nào, nên nó sai với mọi số. Phép biến đổi giữ nguyên tập nghiệm, nên phương trình ban đầu cũng sai với mọi số.

::: example ex:how-never (Vô nghiệm, theo từng bước có tên)
Chứng tỏ rằng $3(x + 1) = 3x + 1$ vô nghiệm.

$$
\begin{aligned} 3(x + 1) &= 3x + 1 && \text{phương trình} \\ 3x + 3 &= 3x + 1 && \text{Bước 1: khai triển vế trái} \\ 3 &= 1 && \text{Bước 2: bớt } 3x \text{ ở cả hai vế} \end{aligned}
$$

Bước 3: đọc kết quả. Câu $3 = 1$ sai với mọi số. Các phương trình trong chuỗi là những [[equivalent-equations|phương trình tương đương]], nên phương trình ban đầu có tập nghiệm $\{\ \}$.
:::

Đồ thị cho thấy cùng một điều. Hãy vẽ đồ thị của mỗi vế, như trong Chương 7. Một nghiệm là hoành độ $x$ của một điểm mà hai đồ thị cắt nhau. @fig:how-lines vẽ đồ thị cho ba phương trình của các tấm thẻ.

::: figure fig:how-lines {fig=s11-how-lines width=0.95}
Đồ thị của hai vế. (a) Các đường thẳng $y = 2x + 3$ và $y = 5$ cắt nhau tại một điểm, $(1, 5)$. (b) Các đường thẳng $y = 2x + 3$ và $y = 2x + 5$ có cùng độ dốc, nên chúng không bao giờ cắt nhau. (c) Hai vế cho cùng một đường thẳng.
:::

Khi ẩn có cùng hệ số ở cả hai vế, hai đường thẳng có cùng độ dốc. Khi đó chúng không bao giờ cắt nhau, hoặc chúng là cùng một đường thẳng.

## Mọi số đều là nghiệm

Bây giờ lấy $2(x + 3) = 2x + 6$. Khai triển vế trái, bạn được $2x + 6 = 2x + 6$. Hai vế là cùng một biểu thức. Vậy với mọi số $x$, hai vế có cùng giá trị, và mọi số đều thỏa mãn phương trình. @fig:how-area cho thấy lý do qua diện tích: một hình chữ nhật $2$ nhân $x + 3$ được chia thành hai phần $2x$ và $6$.

::: figure fig:how-area {fig=s11-how-area width=0.45}
Một hình chữ nhật có chiều cao $2$ và chiều rộng $x + 3$. Diện tích của nó là $2(x + 3)$, và cũng là $2x + 6$, tổng của hai phần. Điều này đúng với mọi chiều rộng $x$.
:::

::: definition def:how-identity (Hằng đẳng thức)
Một phương trình là một **hằng đẳng thức** nếu mọi số đều là nghiệm của nó. Một phương trình là hằng đẳng thức khi và chỉ khi hai vế của nó là hai [[equivalent-expressions|biểu thức tương đương]].
:::

::: lean def:how-identity
:::

Vậy $2(x + 3) = 2x + 6$ là một hằng đẳng thức, và $x + x = 2x$ từ Chương 5 cũng là một hằng đẳng thức. Tập nghiệm của một hằng đẳng thức là tập hợp mọi số. Để chứng minh một phương trình là hằng đẳng thức, hãy biến đổi từng bước một vế thành vế kia bằng các tính chất của Chương 3. Mỗi bước cho một biểu thức tương đương.

::: example ex:how-identity-proof (Một hằng đẳng thức theo từng bước có tên)
Chứng tỏ rằng $3(x - 2) + x = 4x - 6$ là một hằng đẳng thức.

$$
\begin{aligned} 3(x - 2) + x &= 3x - 6 + x && \text{Bước 1: phá ngoặc} \\ &= 4x - 6 && \text{Bước 2: thu gọn các hạng tử đồng dạng} \end{aligned}
$$

Bước 3: so sánh. Vế trái tương đương với $4x - 6$, chính là vế phải. Vậy mọi số đều thỏa mãn phương trình. Để chắc chắn, hãy thử một số: với $x = 5$, vế trái là $3 \cdot 3 + 5 = 14$ và vế phải là $20 - 6 = 14$.
:::

Nếu bạn chuyển mọi hạng tử về một vế, một hằng đẳng thức trở thành $0 = 0$. Ví dụ, bớt $2x + 6$ ở cả hai vế của $2x + 6 = 2x + 6$. Câu $0 = 0$ đúng với mọi số, nên tập nghiệm là tập hợp mọi số.

::: example ex:how-not-identity (Không phải ví dụ: đúng với hai số, không đúng với mọi số)
$x^2 = 3x - 2$ có phải là một hằng đẳng thức không? Thử $x = 1$: $1 = 1$. Thử $x = 2$: $4 = 4$. Cả hai lần thử đều khớp, nhưng hãy thử $x = 0$: vế trái là $0$ còn vế phải là $-2$. Một số làm hai vế khác nhau là một phản ví dụ. Vậy phương trình này không phải là hằng đẳng thức. Tập nghiệm của nó là $\{1, 2\}$, và nó không phải là phương trình bậc nhất.
:::

## Ba loại đặt cạnh nhau

Với một phương trình bậc nhất, có ba loại sau:

- một nghiệm: các phép biến đổi kết thúc ở một phương trình như $x = 1$;
- vô nghiệm: các phép biến đổi kết thúc ở một câu sai như $3 = 5$, và tập nghiệm là $\{\ \}$;
- mọi số đều là nghiệm: các phép biến đổi kết thúc ở một câu đúng như $0 = 0$, và phương trình là một hằng đẳng thức.

::: pitfall pit:how-zero-equals-zero (0 = 0 không có nghĩa là x = 0)
Khi các phép biến đổi kết thúc ở $0 = 0$, một số bạn viết “$x = 0$”. Nhưng câu $0 = 0$ không nói gì về $x$. Nó đúng với mọi số. Hãy viết “mọi số đều là nghiệm”. Với $2(x + 3) = 2x + 6$, số $x = 4$ cũng là một nghiệm: $14 = 14$.
:::

::: pitfall pit:how-false-sentence (Một câu sai ở cuối cũng là một đáp số)
Khi các phép biến đổi kết thúc ở $3 = 5$, bạn không làm sai, nếu mỗi bước đều đúng. Kết quả cho bạn biết phương trình vô nghiệm. Hãy kiểm tra lại các bước một lần, rồi viết tập nghiệm $\{\ \}$. Đừng viết $x = 0$: số $0$ không phải là nghiệm của $2x + 3 = 2x + 5$, vì $3 \ne 5$.
:::

::: pitfall pit:how-table-not-proof (Một bảng khớp không phải là một phép chứng minh)
Phương trình $x^2 = 3x - 2$ đúng tại $x = 1$ và tại $x = 2$, nhưng nó không phải là hằng đẳng thức. Một bảng có thể chỉ ra rằng một phương trình không phải là hằng đẳng thức: chỉ cần một cột không khớp. Để chỉ ra rằng nó là hằng đẳng thức, bạn cần một lý do cho mọi số, chẳng hạn một chuỗi các biểu thức tương đương.
:::

::: check chk:how-three-kinds
1. Cho biết mỗi phương trình sau thuộc loại nào: $4x - 1 = 7$, $4x - 1 = 4x + 7$, $4(x - 1) = 4x - 4$.
2. Chứng minh rằng $5(x + 2) - 3x = 2x + 10$ là một hằng đẳng thức.
3. Một bạn giải một phương trình và được $0 = 0$, rồi viết $x = 0$. Sai ở đâu?
4. Đổi một số trong $6x + 2 = 6x + 9$ để nó trở thành một hằng đẳng thức.
:::
