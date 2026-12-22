---
title: Chuỗi các hàm phức
source: content/N5-complex-analysis/02-complex-power-series/01-cps-series.md
source_hash: "33164024"
translator: agent
reviewed_by: ""
---

Một [[series|chuỗi]] số phức $\sum_{n \ge 0} a_n$ hội tụ khi các tổng riêng $s_n = a_0 + \dots + a_n$ của nó hội tụ trong $\mathbb{C}$. Vì $|\operatorname{Re} w|, |\operatorname{Im} w| \le |w| \le |\operatorname{Re} w| + |\operatorname{Im} w|$, chuỗi $\sum a_n$ hội tụ khi và chỉ khi $\sum \operatorname{Re} a_n$ và $\sum \operatorname{Im} a_n$ hội tụ, và khi đó
$$ \sum_{n=0}^\infty a_n = \sum_{n=0}^\infty \operatorname{Re} a_n + i \sum_{n=0}^\infty \operatorname{Im} a_n . $$
Các số hạng của một chuỗi hội tụ dần tới $0$, vì $a_n = s_n - s_{n-1}$.

## Hội tụ tuyệt đối

Chuỗi $\sum a_n$ hội tụ tuyệt đối khi $\sum |a_n|$ hội tụ, như trong N1 ([[absolute-convergence|hội tụ tuyệt đối]]). Mặt phẳng $\mathbb{C}$ đầy đủ, nên một chuỗi hội tụ tuyệt đối thì hội tụ, như trong N3 (@thm:nsp-absolute-series).

Hai định lý của N1 về chuỗi hội tụ tuyệt đối vẫn đúng, với cùng chứng minh. Mỗi cách [[rearrangement|sắp xếp lại]] một chuỗi hội tụ tuyệt đối cho một chuỗi hội tụ tuyệt đối tới cùng tổng (@prop:ser-rearrange-absolute). [[cauchy-product|Tích Cauchy]] của hai chuỗi hội tụ tuyệt đối, tức là chuỗi $\sum c_n$ với $c_n = \sum_{k=0}^{n} a_k b_{n-k}$, hội tụ tuyệt đối tới tích của hai tổng (@thm:cauchy-product).

## Hội tụ đều trên các tập của mặt phẳng

Cho $E$ là một tập số phức, và cho $f_n \colon E \to \mathbb{C}$ là các hàm. Dãy $f_n$ hội tụ đều trên $E$ tới $f$ khi
$$ \sup_{z \in E} |f_n(z) - f(z)| \to 0 . $$
Đây là [[uniform-convergence-metric|hội tụ đều của ánh xạ]] cho các ánh xạ vào không gian mêtric $\mathbb{C}$, như trong N3, Chương 7. Một chuỗi $\sum f_n$ hội tụ đều trên $E$ khi các tổng riêng của nó hội tụ đều. Giới hạn đều của các hàm liên tục là hàm liên tục (@thm:nsp-uniform-limit), nên tổng của một chuỗi hội tụ đều các hàm liên tục là hàm liên tục.

N1 và N3 chứng minh tiêu chuẩn sau cho các hàm thực (@thm:weierstrass-m-test, @prop:nsp-m-test). Chứng minh cho các hàm phức cũng vậy.

::: proposition prop:cps-m-test (Tiêu chuẩn M Weierstrass)
Cho $f_n \colon E \to \mathbb{C}$ là các hàm trên một tập $E \subseteq \mathbb{C}$, và cho $M_n$ là các số với $|f_n(z)| \le M_n$ với mọi $z \in E$ và $\sum M_n < \infty$. Khi đó $\sum f_n$ hội tụ tuyệt đối tại mỗi điểm của $E$ và hội tụ đều trên $E$, và tổng $f$ của nó thỏa
$$ \Big| f(z) - \sum_{k=0}^{n} f_k(z) \Big| \le \sum_{k=n+1}^{\infty} M_k \qquad \text{với mọi } z \in E . $$ {#eq:cps-m-test}
Nếu mỗi $f_n$ liên tục trên $E$ thì $f$ liên tục trên $E$.
:::

::: proof
Với mỗi $z$, chuỗi hội tụ tuyệt đối nhờ so sánh với $\sum M_n$. Phần đuôi của $\sum f_k(z)$ sau $n$ số hạng có môđun không quá $\sum_{k > n} M_k$, và điều đó cho @eq:cps-m-test. Vế phải không phụ thuộc $z$ và dần tới $0$, nên sự hội tụ là đều. Khẳng định cuối suy ra từ @thm:nsp-uniform-limit.
:::

::: lean prop:cps-m-test
:::

Tiêu chuẩn M đòi hỏi các cận cho giá trị tuyệt đối. Nó không nhận ra được một chuỗi hội tụ đều chỉ nhờ các số hạng triệt tiêu lẫn nhau, và @exr:cps-fejer cho một chuỗi như vậy. Tuy nhiên, với chuỗi lũy thừa, tiêu chuẩn M là công cụ chính.

::: pitfall pit:cps-uniform-open
Một chuỗi có thể hội tụ tại mỗi điểm của một tập mở mà không hội tụ đều trên tập đó, như chuỗi hình học cho thấy trên $|z| < 1$: phần dư $z^{n+1}/(1 - z)$ của nó không bị chặn ở đó. Với $M_n = r^n$, tiêu chuẩn M cho sự hội tụ đều trên mỗi đĩa đóng $|z| \le r$ với $r < 1$. Đối với tính liên tục thì điều này không quan trọng. Mỗi điểm của đĩa mở nằm trong một đĩa đóng như vậy, và tính liên tục tại một điểm chỉ phụ thuộc vào các giá trị gần điểm đó.
:::

Sự hội tụ đều trên mỗi tập con compact của một tập mở là khái niệm đúng cho phần còn lại của cuốn sách. Mỗi tập con compact của đĩa đơn vị nằm trong một đĩa đóng $|z| \le r$ với $r < 1$, nên chuỗi hình học hội tụ theo nghĩa này trên đĩa đơn vị.

::: check chk:cps-series
1. Chuỗi $\sum_{n \ge 0} \left( \frac{1 + i}{2} \right)^n$ có hội tụ không? Tìm tổng của nó.
2. Chứng tỏ rằng $\sum_{n \ge 1} \frac{z^n}{n^3 + |z|}$ hội tụ đều trên $|z| \le 1$.
3. Trên những đĩa đóng $|z| \le r$ nào thì tiêu chuẩn M cho sự hội tụ đều của $\sum_{n \ge 0} 2^n z^n$?
:::
