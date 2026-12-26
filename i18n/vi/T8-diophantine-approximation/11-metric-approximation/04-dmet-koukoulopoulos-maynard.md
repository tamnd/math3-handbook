---
title: "Giả thuyết năm 1941 và chứng minh của nó"
source: content/T8-diophantine-approximation/11-metric-approximation/04-dmet-koukoulopoulos-maynard.md
source_hash: "b280fac6"
translator: agent
reviewed_by: ""
---

Trong @ex:dmet-counterexample, tổng có thừa số $\varphi(q)/q$ hội tụ. Duffin và Schaeffer phỏng đoán rằng đây là trở ngại duy nhất. Giả thuyết của họ, **giả thuyết Duffin-Schaeffer**, đã là bài toán mở trong gần tám mươi năm. Bây giờ nó là một định lý.

::: theorem thm:dmet-koukoulopoulos-maynard (Koukoulopoulos và Maynard, phát biểu mà không chứng minh) {lean="none: the proof is not in Mathlib"}
Cho $\psi \geq 0$ là một hàm bất kỳ. Khi đó $\operatorname{leb}(W(\psi)) = 1$ nếu $\sum_q\psi(q)\frac{\varphi(q)}q = \infty$, và $\operatorname{leb}(W(\psi)) = 0$ nếu tổng này hữu hạn.
:::

Nửa hội tụ là @prop:dmet-convergence. Nửa phân kỳ là **định lý Koukoulopoulos-Maynard** từ năm 2020 [@koukoulopoulosmaynard2020]. Ta không chứng minh nó, và không có chứng minh nào của quyển này dùng nó. Dưới đây là kế hoạch của chứng minh.

1. Như trong mục trước, ta có thể lấy $\psi \leq \frac12$, và theo @thm:dmet-gallagher, chỉ cần một độ đo dương. Xét một miền $X \leq q \leq Y$ mà trong đó tổng của $\operatorname{leb}(A_q)$ nằm giữa $1$ và $2$. Chỉ cần chặn $\sum\sum\operatorname{leb}(A_q \cap A_r)$ trên miền này bởi một hằng số.
2. Một phép đếm tinh hơn phép đếm trong @lem:dmet-overlap cho các thừa số $\varphi(q)/q$ và $\varphi(r)/r$ với hầu hết các cặp. Một cặp xấu có hai tính chất. Số $\gcd(q, r)$ lớn: số lớn hơn trong hai số $q\psi(r)$ và $r\psi(q)$ không lớn hơn nó nhiều. Và $qr/\gcd(q, r)^2$ có nhiều ước nguyên tố nhỏ.
3. Nối $q$ và $r$ bằng một cạnh nếu cặp này xấu. Ta phải chứng tỏ rằng đồ thị này có ít cạnh. Giả sử nó có nhiều cạnh. Khi đó nhiều cặp số có một ước chung lớn. Câu hỏi là liệu điều này có phải có một lý do hay không: một số lớn cố định chia hết nhiều $q$ trong đó.
4. Lần lượt với từng số nguyên tố $p$, chuyển sang một đồ thị nhỏ hơn. Trong đồ thị này, số mũ của $p$ là như nhau với mọi $q$ ở một phía, và như nhau với mọi $r$ ở phía kia. Bước này được làm sao cho một đại lượng không giảm: đại lượng ấy cân nhắc mật độ các cạnh, độ đo của hai phía và cái lợi từ số nguyên tố $p$. Khi đã xong mọi số nguyên tố, ước chung được cố định, và đồ thị dày đến nỗi độ lớn của các số mâu thuẫn với việc có nhiều số nguyên tố nhỏ trong $qr/\gcd(q, r)^2$.

@fig:dmet-gcd-graph cho thấy một đồ thị như vậy trong một miền nhỏ.

::: figure fig:dmet-gcd-graph {fig=t8-dmet-gcd-graph width=0.72}
Một đồ thị các phần chồng nhau lớn cho các số từ $2$ đến $60$ và $\psi = \frac18$. Một cạnh nối $q$ và $r$ nếu $\operatorname{leb}(A_q \cap A_r)$ ít nhất gấp đôi tích của các độ đo. Có $34$ cạnh. Sáu cạnh nét đứt nối các số nguyên tố cùng nhau. Các số không có cạnh nào thì không được vẽ.
:::

Trong $28$ trên tổng số $34$ cặp, hai số có một ước chung lớn hơn $1$, và không có cạnh nào nối hai số nguyên tố.

## Nhiều số

Cho $n \geq 2$. Với một điểm $\xi \in [0, 1)^n$, ta hỏi có hay không vô hạn $q$ cùng các số nguyên $a_1, \dots, a_n$, đều nguyên tố cùng nhau với $q$, sao cho $\lvert\xi_i - \frac{a_i}q\rvert < \frac{\psi(q)}q$ với mọi $i$. Các tập ứng với $q$ bây giờ là tích của $n$ bản sao của $A_q$. Thừa số $\varphi(q)/q$ xuất hiện $n$ lần trong độ đo, và điều này giúp chống lại các phần chồng nhau lớn.

::: theorem thm:dmet-pollington-vaughan (Pollington và Vaughan, phát biểu mà không chứng minh) {lean="none: the proof is not in Mathlib"}
Cho $n \geq 2$ và $\psi \geq 0$. Tập các điểm này có độ đo $1$ nếu $\sum_q\bigl(\psi(q)\frac{\varphi(q)}q\bigr)^n = \infty$, và có độ đo $0$ nếu tổng này hữu hạn.
:::

Kết quả này là từ năm 1990 [@pollingtonvaughan1990], ba mươi năm trước trường hợp $n = 1$.

Có một dạng với một phép dịch. Cho $\gamma$ là một số thực cố định, và xét điều kiện $\lVert q\xi - \gamma\rVert < \psi(q)$, trong đó số nguyên gần $q\xi - \gamma$ nhất không nhất thiết nguyên tố cùng nhau với $q$. Giả thuyết không thuần nhất yếu nói rằng hầu mọi $\xi$ có vô hạn nghiệm nếu $\sum_q\psi(q)\varphi(q)/q$ phân kỳ. Với $\gamma = 0$, điều này suy ra từ @thm:dmet-koukoulopoulos-maynard. Với $\gamma \neq 0$, tính đến ngày 2026-12-25, đây là một bài toán mở trong các tài liệu đã qua phản biện mà ta biết. Beresnevich, Hauke và Velani có một chứng minh cho $\gamma$ hữu tỉ trong một bản thảo năm 2024 [@beresnevichhaukevelani2024]. Một bản thảo ngày 25 tháng 9 năm 2026 tuyên bố một chứng minh cho mọi $\gamma$ [@openai2026duffin]; nó chưa qua phản biện, và ở đây không có gì dựa vào nó.

Từ “yếu” có lý do của nó. Nếu số nguyên phải nguyên tố cùng nhau với $q$, phát biểu sẽ mạnh hơn. Một bản thảo ngày 23 tháng 12 năm 2026 tuyên bố rằng với mỗi $\gamma \neq 0$ có một hàm $\psi$ mà với nó phát biểu mạnh hơn là sai [@hauketreuer2026]. Bản thảo này chưa qua phản biện.

::: check chk:dmet-koukoulopoulos-maynard
1. Nửa nào của @thm:dmet-koukoulopoulos-maynard có chứng minh trong chương này?
2. Cho $\psi(q) = \frac12$ nếu $q$ là tích của $j$ số nguyên tố đầu tiên với một $j$ nào đó, và $\psi(q) = 0$ nếu không. Có áp dụng được @thm:dmet-duffin-schaeffer không?
3. Cho $\psi(q) = \frac12$ với vô hạn $q$. Chứng tỏ rằng $\operatorname{leb}(W(\psi)) = 1$ nếu $\varphi(q)/q \geq \frac1{10}$ với vô hạn $q$ trong số đó.
:::
