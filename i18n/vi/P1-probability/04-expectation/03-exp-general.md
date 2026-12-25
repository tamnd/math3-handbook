---
title: Định nghĩa tổng quát
source: content/P1-probability/04-expectation/03-exp-general.md
source_hash: "3a047b69"
translator: agent
reviewed_by: ""
---

Ở một trạm xe buýt, trong một nửa số lần bạn đến, xe buýt đã đứng sẵn ở đó, và bạn chờ 0 phút. Trong các lần còn lại, bạn chờ một khoảng thời gian có phân phối đều trên $[0, 10]$. Thời gian chờ $W$ có $\mathbb{P}(W = 0) = \frac12$, nên nó không có mật độ. Tập giá trị của nó không đếm được, nên nó cũng không rời rạc. Hàm phân phối của nó có một bước nhảy tại 0 và một đoạn dốc trên $[0, 10]$. Câu trả lời $\frac12 \cdot 0 + \frac12 \cdot 5 = 2.5$ phút là tự nhiên, nhưng không định nghĩa nào trong hai định nghĩa của ta cho kết quả đó.

Ta cần một định nghĩa cho mọi biến ngẫu nhiên. Ý tưởng là ý tưởng của chuyến xe buýt ở @sec:exp-densities: làm tròn biến xuống một lưới, lấy trung bình có trọng số hữu hạn, rồi cho lưới mịn dần. Henri Lebesgue xây dựng tích phân trên ý tưởng này năm 1902 [@lebesgue1902], và Andrey Kolmogorov dùng nó năm 1933 để định nghĩa kỳ vọng trên mọi không gian xác suất [@kolmogorov1933].

## Làm tròn xuống

Với $n = 1, 2, 3, \ldots$ và một số thực $x \ge 0$, đặt
$$ \psi_n(x) = \min\big(n, \ 2^{-n} \lfloor 2^n x \rfloor\big) . $$
Như vậy $\psi_n$ làm tròn $x$ xuống lưới có bước $2^{-n}$, và cắt kết quả tại $n$. Hàm $\psi_n$ nhận hữu hạn giá trị $0, 2^{-n}, 2 \cdot 2^{-n}, \ldots, n$. Ba tính chất sau suy ra từ định nghĩa.

1. $0 \le \psi_n(x) \le x$.
2. $\psi_n(x) \le \psi_{n+1}(x)$, vì $\lfloor 2^{n+1} x \rfloor \ge 2 \lfloor 2^n x \rfloor$.
3. $\psi_n(x) \to x$: khi $n \ge x$, phép cắt không có tác dụng, và $0 \le x - \psi_n(x) < 2^{-n}$.

Cho $X \ge 0$ là một biến ngẫu nhiên. Khi đó $X_n = \psi_n(X)$ là một biến ngẫu nhiên nhận hữu hạn giá trị. Biến cố $\{X_n = n\}$ là $\{X \ge n\}$, và với $v = k 2^{-n} < n$, biến cố $\{X_n = v\}$ là $\{v \le X < v + 2^{-n}\}$. Vậy $\mathbb{E}[X_n]$ là một tổng hữu hạn, theo @def:expectation-discrete. Theo ba tính chất trên, các biến $X_n$ tăng theo $n$ và dần tới $X$ tại mọi kết cục, và các giá trị trung bình $\mathbb{E}[X_n]$ tăng theo $n$.

## Định nghĩa

::: definition def:expectation-general (Kỳ vọng của một biến ngẫu nhiên)
Cho $X \ge 0$ là một biến ngẫu nhiên trên một không gian xác suất. Kỳ vọng của nó là giới hạn
$$ \mathbb{E}[X] = \lim_{n \to \infty} \mathbb{E}[\psi_n(X)] \in [0, \infty] $$
của một dãy tăng. Bây giờ cho $X$ là một biến ngẫu nhiên bất kỳ, và đặt $X^+ = \max(X, 0)$ và $X^- = \max(-X, 0)$, sao cho $X = X^+ - X^-$ và $|X| = X^+ + X^-$. Ta nói $X$ **khả tích** khi $\mathbb{E}[|X|] < \infty$. Khi đó $\mathbb{E}[X^+]$ và $\mathbb{E}[X^-]$ hữu hạn, và kỳ vọng của $X$ là
$$ \mathbb{E}[X] = \mathbb{E}[X^+] - \mathbb{E}[X^-] . $$
:::

::: lean def:expectation-general
:::

Kỳ vọng của $X$ là tích phân của $X$ trên $\Omega$ theo $\mathbb{P}$, và nó cũng được viết là $\int_\Omega X \, d\mathbb{P}$. Mỗi $\mathbb{E}[\psi_n(X)]$ chỉ dùng các xác suất $\mathbb{P}(a \le X < b)$ và $\mathbb{P}(X \ge n)$. Vậy kỳ vọng chỉ phụ thuộc vào phân phối của $X$: hai biến ngẫu nhiên có cùng phân phối thì có cùng kỳ vọng, hoặc cùng không có kỳ vọng.

Vì sao lại là các lũy thừa của 2, và vì sao lại từ dưới lên? Mọi cách làm tròn xuống khác, với các lưới mịn dần, đều cho cùng một giới hạn. Đây là phần thứ nhất của định lý tiếp theo, và chứng minh của nó cần lý thuyết độ đo của N6. Phần thứ hai nói rằng định nghĩa mới không làm thay đổi các câu trả lời cũ, và ta chứng minh nó ngay bây giờ.

::: theorem thm:exp-general-agrees (Kỳ vọng tổng quát mở rộng hai trường hợp)
1. Cho $X \ge 0$ là một biến ngẫu nhiên, và cho $Y_1 \le Y_2 \le \cdots$ là các biến ngẫu nhiên nhận hữu hạn giá trị, dần tới $X$ tại mọi kết cục, với $Y_n \ge 0$. Khi đó $\mathbb{E}[Y_n] \to \mathbb{E}[X]$. (Chứng minh ở N6.)
2. Một biến ngẫu nhiên rời rạc khả tích khi và chỉ khi nó có kỳ vọng theo nghĩa của @def:expectation-discrete, và hai kỳ vọng bằng nhau.
3. Một biến ngẫu nhiên có mật độ khả tích khi và chỉ khi nó có kỳ vọng theo nghĩa của @def:expectation-density, và hai kỳ vọng bằng nhau.
:::

::: proof
Ta chứng minh phần 2 và phần 3. Trong mỗi trường hợp, trước hết ta chứng minh rằng $\mathbb{E}[X^+]$ là tổng hoặc tích phân trên các giá trị dương. Cùng chứng minh đó cho $-X$ cho ta $\mathbb{E}[X^-]$, và các khẳng định suy ra bằng phép cộng và phép trừ.

Phần 2. Cho $X$ có các giá trị $x \in S$ và hàm khối xác suất $p_X$. Giá trị $\psi_n(X^+) = v$ xảy ra khi $X$ nhận một trong các giá trị $x$ với $\psi_n(x^+) = v$. Theo tính cộng tính đếm được, và vì một tổng các số hạng không âm có thể nhóm theo bất kỳ cách nào,
$$ \mathbb{E}[\psi_n(X^+)] = \sum_{x \in S} \psi_n(x^+) \, p_X(x) . $$
Mỗi số hạng không vượt quá $x^+ p_X(x)$, nên $\mathbb{E}[\psi_n(X^+)] \le \sum_x x^+ p_X(x)$. Ngược lại, cho $E \subseteq S$ là một tập hữu hạn. Khi đó $\mathbb{E}[\psi_n(X^+)] \ge \sum_{x \in E} \psi_n(x^+) \, p_X(x)$, và tổng hữu hạn này dần tới $\sum_{x \in E} x^+ p_X(x)$. Vậy $\mathbb{E}[X^+] \ge \sum_{x \in E} x^+ p_X(x)$ với mọi tập hữu hạn $E$, và do đó cũng đúng với cận trên đúng theo $E$. Vậy $\mathbb{E}[X^+] = \sum_{x \in S} x^+ p_X(x)$, trong $[0, \infty]$.

Phần 3. Cho $X$ có mật độ $f$. Với $v = k 2^{-n} < n$, ta có $\mathbb{P}(\psi_n(X^+) = v) = \int_v^{v + 2^{-n}} f$, trừ tại $v = 0$, nơi biến cố còn chứa cả $\{X < 0\}$. Nhưng ở đó giá trị là $v = 0$, nên phần này không đóng góp gì vào giá trị trung bình. Ngoài ra $\mathbb{P}(\psi_n(X^+) = n) = \int_n^\infty f$. Vì $\psi_n$ không đổi trên mỗi đoạn,
$$ \mathbb{E}[\psi_n(X^+)] = \int_0^\infty \psi_n(x) f(x) \, dx . $$
Từ $\psi_n(x) \le x$, ta được $\mathbb{E}[\psi_n(X^+)] \le \int_0^\infty x f(x) \, dx$. Từ $\psi_n(x) > x - 2^{-n}$ trên $[0, n)$, ta được
$$ \mathbb{E}[\psi_n(X^+)] \ge \int_0^n \psi_n(x) f(x) \, dx \ge \int_0^n x f(x) \, dx - 2^{-n} . $$
Khi $n \to \infty$, vế phải dần tới $\int_0^\infty x f(x) \, dx$, hữu hạn hoặc vô hạn. Vậy $\mathbb{E}[X^+] = \int_0^\infty x f(x) \, dx$.
:::

::: lean thm:exp-general-agrees
:::

Từ đây trở đi, $\mathbb{E}[X]$ là kỳ vọng theo @def:expectation-general. Ta tính nó bằng một tổng khi $X$ rời rạc và bằng một tích phân khi $X$ có mật độ. Với một định lý đúng cho mọi biến ngẫu nhiên, ta chứng minh trong hai trường hợp này, và ghi rõ chỗ nào chứng minh tổng quát phải chờ đến N6.

## Ví dụ

::: example ex:exp-general-uniform (Ví dụ mẫu: phân phối đều tính từ định nghĩa)
Cho $X$ có phân phối đều trên $[0, 1]$. Với $n \ge 1$, phép cắt tại $n$ không có tác dụng, và $\psi_n(X) = k 2^{-n}$ khi $X \in [k 2^{-n}, (k + 1) 2^{-n})$, một biến cố có xác suất $2^{-n}$. Do đó
$$ \mathbb{E}[\psi_n(X)] = \sum_{k=0}^{2^n - 1} k 2^{-n} \cdot 2^{-n} = 2^{-2n} \cdot \frac{(2^n - 1) 2^n}{2} = \frac{1 - 2^{-n}}{2} \to \frac12 . $$
Các tổng tiến tới $\frac12$ từ phía dưới, đúng như @thm:exp-general-agrees khẳng định.
:::

::: example ex:exp-general-bus (Trạm xe buýt)
Với thời gian chờ $W$ ở đầu mục, $\psi_n(W) = v$ xảy ra khi xe buýt đã có ở đó và $v = 0$, hoặc khi không có xe buýt và thời gian chờ đều được làm tròn xuống thành $v$. Vậy $\mathbb{E}[\psi_n(W)] = \frac12 \cdot 0 + \frac12 \, \mathbb{E}[\psi_n(U)]$, trong đó $U$ có phân phối đều trên $[0, 10]$. Khi $n \to \infty$, đại lượng này dần tới $\frac12 \cdot 5 = 2.5$ phút, đúng câu trả lời tự nhiên.
:::

Một phản ví dụ: một biến ngẫu nhiên $X$ có phân phối Cauchy của @sec:exp-densities không khả tích. Phần 3 của @thm:exp-general-agrees cho $\mathbb{E}[X^+] = \mathbb{E}[X^-] = \infty$. Hiệu $\infty - \infty$ không có nghĩa, và $X$ không có kỳ vọng.

::: pitfall pit:exp-integrable-both (Khả tích đòi hỏi cả hai phần)
Với $X \ge 0$, “khả tích” và “$\mathbb{E}[X] < \infty$” có cùng nghĩa. Với một biến nhận cả hai dấu, chuyện một giới hạn nào đó của các tích phân hữu hạn là chưa đủ: các tích phân đối xứng của phân phối Cauchy dần tới 0. Tính khả tích đòi hỏi $\mathbb{E}[X^+] < \infty$ và $\mathbb{E}[X^-] < \infty$, điều này tương đương với $\mathbb{E}[|X|] < \infty$.
:::

::: check chk:exp-general
1. Tính $\psi_1(x)$, $\psi_2(x)$ và $\psi_3(x)$ với $x = 1.7$.
2. Một biến ngẫu nhiên có $\mathbb{E}[X^+] = 3$ và $\mathbb{E}[X^-] = \infty$. Nó có khả tích không? Nó có kỳ vọng không?
3. Một thời gian chờ $W$ bằng 0 với xác suất $\frac13$, và trong trường hợp còn lại nó có phân phối mũ với cường độ 1. Hãy đoán $\mathbb{E}[W]$ như ở @ex:exp-general-bus.
:::
