---
title: Hàm sinh mômen và giới hạn
source: content/P1-probability/11-central-limit-theorem/04-clt-mgf-continuity.md
source_hash: "21c9f995"
translator: agent
reviewed_by: ""
---

Chứng minh của de Moivre và Laplace dùng các xác suất nhị thức chính xác. Với tổng của các biến tổng quát, phân phối của $S_n$ là tích chập của $n$ phân phối, và không có công thức nào cho nó. Chương 9 đã cho một công cụ biến tổng các biến độc lập thành một tích: hàm sinh mômen $M_X(t) = \mathbb{E}[e^{tX}]$ (@def:mgf), với $M_{X+Y} = M_X M_Y$ cho $X$ và $Y$ độc lập (@thm:mgf-sum-independent). Tích của $n$ thừa số bằng nhau là một lũy thừa, và lũy thừa có giới hạn mà ta tính được. Mắt xích còn thiếu là một định lý biến sự hội tụ của các hàm sinh mômen thành hội tụ theo phân phối.

## Định lý liên tục

::: theorem thm:mgf-continuity (Định lý liên tục cho hàm sinh mômen)
Cho $Z, Z_1, Z_2, \ldots$ là các biến ngẫu nhiên, và cho $t_0 > 0$. Giả sử $M_Z(t)$ và mỗi $M_{Z_n}(t)$ hữu hạn với $|t| < t_0$, và
$$ M_{Z_n}(t) \to M_Z(t) \quad \text{với mọi } t \in (-t_0, t_0) . $$
Khi đó $Z_n \xrightarrow{d} Z$.
:::

::: lean thm:mgf-continuity
:::

Chứng minh cần một định lý compact cho các hàm phân phối, định lý chọn Helly, và nó thuộc về Tập P3. Curtiss đưa ra nó năm 1942 [@curtiss1942], và sách của Billingsley có một chứng minh đầy đủ [@billingsley1995]. Ta mô tả hai ý tưởng của nó.

1. Không có khối lượng nào thoát ra. Cố định $0 < s < t_0$. Theo bất đẳng thức Markov áp dụng cho $e^{sZ_n}$ và cho $e^{-sZ_n}$,
$$ \mathbb{P}(|Z_n| \ge a) \le e^{-sa} \big(M_{Z_n}(s) + M_{Z_n}(-s)\big) . $$
Biểu thức trong ngoặc hội tụ, nên nó bị chặn theo $n$. Do đó $\mathbb{P}(|Z_n| \ge a)$ nhỏ với $a$ lớn, đều theo $n$.
2. Mọi giới hạn đều như nhau. Định lý Helly cho, với mỗi dãy con của các $Z_n$, một dãy con nữa hội tụ theo phân phối đến một biến $W$ nào đó. Bước 1 cho thấy $W$ là một biến ngẫu nhiên thực sự, không có khối lượng tại $\pm\infty$, và $M_W = M_Z$ gần 0. Theo định lý duy nhất cho hàm sinh mômen (@thm:mgf-uniqueness), $W$ có phân phối của $Z$. Nếu một dãy số có tính chất là mọi dãy con của nó có một dãy con nữa với giới hạn $L$, thì chính dãy đó tiến về $L$. Áp dụng điều này cho $F_{Z_n}(x)$ tại mỗi điểm liên tục $x$ của $F_Z$.

Định lý cũng đúng với hàm đặc trưng $\mathbb{E}[e^{itX}]$ thay cho hàm sinh mômen, và khi đó không cần điều kiện hữu hạn nào. Phiên bản đó là định lý liên tục Lévy, và @sec:clt-general dùng nó.

## Giới hạn của các lũy thừa

Hàm sinh mômen của tổng $n$ biến i.i.d. là một lũy thừa bậc $n$. Giới hạn của nó đến từ một mở rộng nhỏ của @prop:elem-exp-limit.

::: lemma lem:clt-exp-limit (Lũy thừa với cơ số thay đổi)
Cho $c_n$ là các số thực với $c_n \to c$. Khi đó $\big(1 + \frac{c_n}{n}\big)^n \to e^c$.
:::

::: proof
Với $n$ lớn ta có $|c_n| < \frac n2$, nên $1 + \frac{c_n}{n} > \frac12$ và lôgarit xác định. Với $|y| \le \frac12$, khai triển Taylor của $\ln(1 + y)$ cho $|\ln(1 + y) - y| \le y^2$. Với $y = \frac{c_n}{n}$,
$$ \Big| n \ln\Big(1 + \frac{c_n}{n}\Big) - c_n \Big| \le \frac{c_n^2}{n} \to 0 , $$
vì $c_n$ bị chặn. Vậy $n \ln(1 + \frac{c_n}{n}) \to c$, và hàm mũ liên tục.
:::

::: lean lem:clt-exp-limit
:::

Cận $|\ln(1 + y) - y| \le y^2$ với $|y| \le \frac12$ suy ra từ chuỗi $\ln(1 + y) - y = -\frac{y^2}{2} + \frac{y^3}{3} - \cdots$. Các số hạng sau số hạng đầu có giá trị tuyệt đối không vượt quá $\frac{y^2}{2}(|y| + |y|^2 + \cdots) \le \frac{y^2}{2}$.

## Hai ví dụ

::: example ex:clt-poisson-normal (Một biến Poisson với kỳ vọng lớn)
Cho $X_\lambda$ có phân phối Poisson với kỳ vọng $\lambda$ (@def:poisson), và đặt $Z_\lambda = \frac{X_\lambda - \lambda}{\sqrt\lambda}$. Hàm sinh mômen của $X_\lambda$ là $\exp(\lambda(e^t - 1))$, nên
$$ \ln M_{Z_\lambda}(t) = -t\sqrt\lambda + \lambda\big(e^{t/\sqrt\lambda} - 1\big) = -t\sqrt\lambda + \lambda\Big(\frac{t}{\sqrt\lambda} + \frac{t^2}{2\lambda} + \frac{t^3}{6\lambda^{3/2}} + \cdots\Big) = \frac{t^2}{2} + \frac{t^3}{6\sqrt\lambda} + \cdots . $$
Khi $\lambda \to \infty$, vế phải tiến về $\frac{t^2}{2}$, lôgarit của hàm sinh mômen của phân phối chuẩn tắc (@prop:mgf-normal). Định lý liên tục cho $Z_\lambda \xrightarrow{d} Z$. Do đó một số đếm Poisson với kỳ vọng lớn gần như chuẩn. Điều này cũng suy ra từ định lý giới hạn trung tâm, vì một biến Poisson với kỳ vọng $n$ là tổng của $n$ biến Poisson độc lập với kỳ vọng 1.
:::

::: example ex:clt-binomial-poisson (Lại giới hạn Poisson)
Cùng phương pháp đó cho giới hạn Poisson của phân phối nhị thức (@thm:poisson-limit). Cho $S_n$ có phân phối nhị thức với các tham số $n$ và $\frac{\lambda}{n}$. Hàm sinh mômen của nó là
$$ M_{S_n}(t) = \Big(1 + \frac{\lambda(e^t - 1)}{n}\Big)^n \to \exp\big(\lambda(e^t - 1)\big) $$
theo @lem:clt-exp-limit, với hằng $c_n = \lambda(e^t - 1)$. Giới hạn là hàm sinh mômen của phân phối Poisson với kỳ vọng $\lambda$, nên $S_n$ hội tụ theo phân phối đến phân phối đó. Ở đây giới hạn là rời rạc. Phép đổi thang khác với định lý giới hạn trung tâm: $p$ thay đổi theo $n$, và $S_n$ không được chuẩn hóa.
:::

::: pitfall pit:clt-mgf-exists (Không phải phân phối nào cũng có hàm sinh mômen)
Định lý liên tục cần các hàm sinh mômen hữu hạn gần 0. Nhiều phân phối không có. Phân phối Cauchy (@def:cauchy-law) có $\mathbb{E}[e^{tX}] = \infty$ với mọi $t \ne 0$, và một phân phối Pareto với mật độ $3x^{-4}$ khi $x \ge 1$ cũng vậy, dù phân phối thứ hai có phương sai hữu hạn. Với những phân phối như vậy, chứng minh của mục tiếp theo không áp dụng được. Hàm đặc trưng luôn tồn tại, vì $|e^{itX}| = 1$, và chúng loại bỏ vấn đề này.
:::

::: check chk:clt-mgf-continuity
1. Cho $Z_n$ có phân phối đều trên $[-\frac1n, \frac1n]$. Tính $M_{Z_n}(t)$ và giới hạn của nó. Định lý liên tục nói gì?
2. Dùng @lem:clt-exp-limit để tìm $\lim_{n \to \infty} \big(1 - \frac{2}{n} + \frac{1}{n^2}\big)^n$.
3. Vì sao phân phối Pareto với mật độ $3x^{-4}$ trên $[1, \infty)$ có phương sai hữu hạn nhưng không có hàm sinh mômen?
:::
