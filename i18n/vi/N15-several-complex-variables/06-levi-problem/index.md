---
title: "Bài toán Levi"
source: content/N15-several-complex-variables/06-levi-problem/index.md
source_hash: "7d62d8cb"
translator: agent
reviewed_by: ""
---

Chương 3 cho biết miền chỉnh hình là gì, và Chương 4 tìm ra một điều kiện mà mỗi miền chỉnh hình đều thỏa mãn: tính giả lồi. Điều kiện này nói về các đạo hàm cấp hai của các hàm thực. Điều kiện này có đủ không? Câu trả lời là “có”, và chứng minh phải tạo ra các hàm chỉnh hình trên $\Omega$ từ một hàm thực. Đó là mũi tên đậm trong @fig:lvpb-implications.

::: figure fig:lvpb-implications {fig=n15-lvpb-implications width=0.8}
Chứng minh dưới dạng một vòng khép kín, cùng với các mục chứa từng bước. Chỉ mũi tên đậm dùng phương trình $\bar\partial$. Điều kiện Levi cần một biên thuộc lớp $C^2$.
:::

Công cụ là việc giải $\bar\partial u = f$ với một trọng. Lấy một tập compact $K$ trong một tập giả lồi $\Omega$ và một điểm $a$ mà một hàm đa điều hòa dưới tách khỏi $K$. Ta nhân hằng số 1 với một hàm cắt ở gần $a$ rồi sửa sai số. Nếu trọng có một cực điểm tại $a$ và lớn ở nơi có sai số thì kết quả là một hàm $F \in \mathcal{O}(\Omega)$ với
$$ F(a) = 1 \qquad \text{và} \qquad \lvert F \rvert \le \varepsilon \text{ trên } K . $$ {#eq:lvpb-goal}
Chỉ riêng từ bổ đề này, lời giải được suy ra trong vài dòng.

Cũng ba bước ấy giải được các bài toán khác cùng loại: xấp xỉ, thác triển từ một siêu phẳng, và tìm các hàm có cực điểm cho trước hoặc có giá trị cho trước. Với các không điểm cho trước, tôpô của $\Omega$ có thể ngăn cản ta, và ta sẽ thấy một ví dụ.

## Mục tiêu

Sau chương này bạn có thể:

- dựng một hàm chỉnh hình có giá trị 1 tại một điểm và nhỏ trên một tập compact, và nói được các hằng số được chọn theo thứ tự nào;
- chứng minh rằng các miền chỉnh hình, các tập lồi chỉnh hình và các tập giả lồi là như nhau;
- quyết định xem những tập compact nào của mặt phẳng là lồi đa thức, và xấp xỉ các hàm trên những tập đó;
- giải bài toán Cousin thứ nhất bằng một phân hoạch đơn vị và một phương trình $\bar\partial u = f$;
- tìm ra trở ngại tôpô trong bài toán Cousin thứ hai.

## Kiến thức cần có

Từ các chương trước của cuốn sách này ta dùng:

- Chương 1: @thm:hsev-taylor, @thm:hsev-identity, @prop:hsev-dbar và @eq:hsev-l2-bound;
- Chương 2: @thm:hart-figure, @thm:hart-laurent, @cor:hart-isolated và @prop:hart-punctured;
- Chương 3: @def:dhol-domain, @lem:dhol-boundary, @def:dhol-hull, @thm:dhol-cartan-thullen, @prop:dhol-operations, @thm:dhol-reinhardt và @def:dhol-polynomial cùng với Mục 3.8;
- Chương 4: @prop:plsh-operations, @prop:plsh-calculus, @thm:plsh-holomorphy, @cor:plsh-local, @prop:plsh-hartogs-domain, @thm:plsh-exhaustion, @cor:plsh-hull, @thm:plsh-levi và @thm:plsh-tube;
- Chương 5: chủ yếu là @thm:dbar-smooth và @lem:dbar-vanish, và bước 2 trong chứng minh của @thm:dbar-hormander.

Một số bài tập dùng @prop:plsh-narasimhan, @lem:plsh-strong, @cor:dbar-degenerate, @cor:dbar-local và @lem:dbar-weyl.

G4 cho ta các phân hoạch đơn vị trơn, @thm:pou-partition-exists. Từ N6 ta dùng @thm:mct-monotone và tọa độ cực, @thm:cvar-polar.

Như trước, $\mathcal{O}(\Omega)$ là tập các hàm chỉnh hình trên $\Omega$, $\lambda$ là độ đo Lebesgue và $\Delta$ là đĩa đơn vị. Chương trình nằm ở `examples/N15/levi-problem/`.
