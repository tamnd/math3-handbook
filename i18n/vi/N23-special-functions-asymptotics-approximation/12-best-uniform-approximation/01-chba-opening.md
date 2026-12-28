---
title: "Đường thẳng tốt nhất cho hàm mũ"
source: content/N23-special-functions-asymptotics-approximation/12-best-uniform-approximation/01-chba-opening.md
source_hash: "24ed8ca7"
translator: agent
reviewed_by: ""
---

## Ba dấu

Ta tìm đường thẳng xấp xỉ $e^x$ tốt nhất trên $[-1, 1]$. Đồ thị là lồi, nên một đường thẳng tốt cắt đồ thị hai lần. Khi đó sai số $e^x - c - sx$ lớn nhất ở hai đầu và có giá trị nhỏ nhất ở giữa.

Lấy hệ số góc của dây cung, $s = \frac{e - e^{-1}}{2} = \sinh 1$. Khi đó các sai số tại $-1$ và tại $1$ bằng nhau, và cả hai bằng $\cosh 1 - c$. Đạo hàm $e^x - s$ bằng 0 tại $t = \ln s = 0.161439$, và sai số tại điểm này là $s - c - s \ln s$. Ta chọn $c$ sao cho hai số ấy chỉ khác nhau về dấu:
$$ c = \tfrac12 \big( \cosh 1 + s - s \ln s \big) = 1.264279 , \qquad d = \cosh 1 - c = \tfrac12 \big( e^{-1} + \sinh 1 \ln \sinh 1 \big) = 0.278802 . $$
Sai số có các giá trị $d$, $-d$, $d$ tại các điểm $-1$, $t$, $1$, và luôn ở giữa $-d$ và $d$.

Một đường thẳng $q$ khác có thể tốt hơn không? Đặt $p(x) = c + sx$ và giả sử $|e^x - q(x)| < d$ tại ba điểm ấy. Khi đó $q - p = (e^x - p) - (e^x - q)$ có cùng dấu với $e^x - p$ tại các điểm này, tức là các dấu $+$, $-$, $+$. Một đường thẳng không thể có các dấu như vậy. Do đó $p$ là đường thẳng tốt nhất, và $E_1(e^x) = 0.278802$.

Chứng minh ngắn này đã dùng ba điều: một sai số có dấu xen kẽ tại ba điểm, độ lớn của sai số tại các điểm đó, và một tính chất của các đường thẳng. Một đường thẳng khác 0 có nhiều nhất một không điểm. Đối với $\mathcal{P}_n$, cùng chứng minh này dùng được với $n + 2$ điểm. Ta được $E_2(e^x) = 0.0450174$ với bốn điểm của @fig:chba-exponential.

## Những câu hỏi của chương

N3 chứng minh rằng có một đa thức tốt nhất (@prop:sw-best-exists) và sai số của đa thức này đạt các giá trị cực trị với dấu xen kẽ (@thm:sw-equioscillation). Còn lại ba câu hỏi.

1. *Xấp xỉ tốt nhất có duy nhất không?* Đối với các đa thức thì có, và @exr:sw-unique có một chứng minh. Đối với các bội của $x$ trên $[0, 1]$ thì không, như ta sẽ chỉ ra trong mục sau. Những không gian nào có tính chất này?
2. *Có phải chỉ các đa thức mới có dấu xen kẽ không?* Ta đã dùng việc một đường thẳng có ít không điểm và việc $[-1, 1]$ có thứ tự. Các đa thức lượng giác trên một đường tròn và các tổng của các hàm mũ cũng có ít không điểm.
3. *Tính xấp xỉ tốt nhất như thế nào?* Trường hợp đường thẳng là dễ, vì ta đã biết sai số đạt cực trị ở đâu. Nói chung, ta phải tìm đồng thời các điểm và đa thức. N3 có một thuật toán cho việc này (@alg:sw-remez), nhưng không chứng minh rằng thuật toán hội tụ.

Haar trả lời câu hỏi thứ nhất vào năm 1918 bằng một điều kiện về các không điểm [@haar1918]. Ta bắt đầu với điều kiện này.

::: check chk:chba-opening
1. Vì sao đường thẳng tốt nhất cho $e^x$ trên $[-1, 1]$ có hệ số góc của dây cung?
2. Một đường thẳng $q$ có các sai số $0.3$, $-0.25$, $0.27$ tại ba điểm $x_0 < x_1 < x_2$ của $[-1, 1]$. Từ đó bạn biết được gì về $E_1(e^x)$?
:::
