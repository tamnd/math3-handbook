---
title: "Phân phối chuẩn có entropy lớn nhất"
source: content/P5-information-theory/10-gaussian-channel/03-gchn-maximum.md
source_hash: "4d53445a"
translator: agent
reviewed_by: ""
---

Một phân phối trên 8 chữ cái có entropy không vượt quá $\log 8$, và phân phối đều đạt giá trị này. Trên cả đường thẳng thì không có entropy lớn nhất: một phân phối đều trên một khoảng dài có $h$ lớn. Câu hỏi chỉ có nghĩa nếu có điều gì đó giữ cho biến nhỏ. Giới hạn tự nhiên nhất là giới hạn dành cho một tín hiệu, tức là một cận cho trung bình của $X^2$.

@fig:gchn-densities vẽ ba mật độ có phương sai 1. Entropy của chúng là 1.792, 1.943 và 2.047. Mật độ chuẩn có entropy lớn nhất trong ba mật độ, và mục này chỉ ra rằng không có mật độ nào với phương sai này có entropy lớn hơn.

::: figure fig:gchn-densities {fig=p5-gchn-densities width=1.0 panels=3}
Ba mật độ có trung bình 0 và phương sai 1. Bên trái: mật độ đều, với $h = \log \sqrt{12} = 1.792$. Ở giữa: mật độ mũ ở cả hai phía của 0, với $h = \log(e \sqrt 2) = 1.943$. Bên phải: mật độ chuẩn, với $h = 2.047$.
:::

## Hai mật độ

Trong Chương 2, phép so sánh hai phân phối cho mọi cận của entropy (@thm:mutu-nonnegative). Với các mật độ, ta làm được điều tương tự. Ta đọc $f \log g$ là 0 tại mỗi điểm mà $f = 0$.

::: lemma lem:gchn-divergence (Độ phân kỳ của hai mật độ) {lean="none: Mathlib có độ phân kỳ của hai độ đo"}
Cho $f$ và $g$ là các mật độ liên tục từng khúc sao cho $f(x) = 0$ ở mọi điểm mà $g(x) = 0$. Giả sử các tích phân của $f \, |\log f|$ và $f \, |\log g|$ hội tụ. Khi đó
$$ D(f \,\Vert\, g) = \int f(x) \log \frac{f(x)}{g(x)} \, dx \ge 0 . $$ {#eq:gchn-divergence}
Dấu bằng xảy ra khi và chỉ khi $f(x) = g(x)$ tại mỗi $x$ mà cả hai hàm liên tục.
:::

::: proof
Đặt $w = g - f - f \ln g + f \ln f$. Hàm này bằng $g$ ở những điểm mà $f = 0$. Ở những điểm mà $f > 0$, ta đặt $t = \frac{g(x)}{f(x)}$, và khi đó $w = f \cdot (t - 1 - \ln t) \ge 0$. Vậy $w \ge 0$ tại mọi điểm. Các mật độ $f$ và $g$ có tích phân bằng 1. Do đó tích phân của $w$ là $1 - 1 + D(f \,\Vert\, g) \ln 2$, và số này ít nhất là 0.

Nếu $f = g$ tại mọi điểm mà cả hai liên tục thì $D(f \,\Vert\, g) = 0$. Ngược lại, giả sử tích phân của $w$ bằng 0. Lấy một điểm $x$ mà cả hai liên tục. Nếu $g(x) = 0$ thì $f(x) = 0$. Nếu $g(x) > 0$ thì $w$ liên tục tại $x$, kể cả trong trường hợp $f(x) = 0$, vì $t \ln t \to 0$ khi $t \to 0$. Một hàm không âm có tích phân bằng 0 thì bằng 0 tại mỗi điểm mà hàm liên tục. Vậy $w(x) = 0$. Khi đó $f(x) > 0$, vì nếu $f(x) = 0$ thì $w(x) = g(x) > 0$. Và $t - 1 - \ln t = 0$ chỉ đúng với $t = 1$.
:::

Trong một khoảng bị chặn, chỉ có hữu hạn điểm bị bỏ qua. Vậy trong trường hợp dấu bằng, $f$ và $g$ là các mật độ của cùng một phân phối.

Với hai phân phối chuẩn, tích phân được tính nhanh. Cho $s, t > 0$. Dưới phân phối $\mathcal{N}(\mu, s)$, trung bình của $\log f$ là $-\frac12 \log(2 \pi e s)$, và trung bình của $x^2$ là $\mu^2 + s$. Vậy
$$ D\big( \mathcal{N}(\mu, s) \,\Vert\, \mathcal{N}(0, t) \big) = \frac12 \log \frac ts + \frac{\log e}2 \Big( \frac{\mu^2 + s}t - 1 \Big) . $$ {#eq:gchn-normal-divergence}
Phần đảo trong @sec:gchn-converse dựa vào công thức này.

## Định lý

::: theorem thm:gchn-gaussian-maximum (Phân phối chuẩn có entropy lớn nhất) {lean="none: một liên kết mới, chưa có trong Mathlib"}
Cho $\sigma > 0$, và cho $X$ có một mật độ liên tục từng khúc, có entropy $h(X)$ và có $\mathbb{E} X^2 \le \sigma^2$. Khi đó
$$ h(X) \le \frac12 \log (2 \pi e \sigma^2) , $$ {#eq:gchn-maximum}
và dấu bằng xảy ra khi và chỉ khi $X$ có phân phối $\mathcal{N}(0, \sigma^2)$.
:::

::: proof
Gọi $f$ là mật độ của $X$ và $g$ là mật độ của $\mathcal{N}(0, \sigma^2)$. Hàm $-\log g(x) = \frac12 \log(2 \pi \sigma^2) + \frac{x^2}{2 \sigma^2} \log e$ là một đa thức bậc 2. Vậy để tính trung bình của hàm này dưới $f$, ta chỉ cần mômen bậc hai:
$$ - \int f(x) \log g(x) \, dx = \frac12 \log(2 \pi \sigma^2) + \frac{\mathbb{E} X^2}{2 \sigma^2} \log e \le \frac12 \log(2 \pi e \sigma^2) . $$
Theo @lem:gchn-divergence, vế trái là $h(X) + D(f \,\Vert\, g) \ge h(X)$. Dấu bằng buộc $D(f \,\Vert\, g) = 0$, nên $X$ có phân phối $\mathcal{N}(0, \sigma^2)$. Chiều ngược lại là @eq:gchn-normal-entropy.
:::

Với $\sigma = 0$ thì không có gì để nói, vì khi đó $X = 0$ với xác suất 1, và $X$ không có mật độ. Với một mật độ thuần, $h(X)$ luôn tồn tại. Nếu chỉ biết phương sai, ta áp dụng định lý cho $X - \mathbb{E} X$. Theo @prop:gchn-scaling, biến này có cùng entropy, nên $h(X) \le \frac12 \log(2 \pi e \operatorname{Var} X)$.

@fig:gchn-maximum minh họa chứng minh với mật độ đều. Đường cong $-\log g$ là một parabol. Hai mật độ có cùng mômen bậc hai cho parabol này cùng một trung bình.

::: figure fig:gchn-maximum {fig=p5-gchn-maximum width=1.0 panels=2}
Bên trái: mật độ đều $f$ trên $[-\sqrt 3, \sqrt 3]$ và mật độ chuẩn $g$. Cả hai có mômen bậc hai bằng 1. Bên phải: hàm $-\log f$ và parabol $-\log g$. Dưới $f$, trung bình của $-\log f$ là 1.792 và trung bình của parabol là 2.047. Dưới $g$, parabol có cùng trung bình 2.047, và đây là $h$ của phân phối chuẩn.
:::

Phương pháp này tổng quát hơn định lý. Hãy tìm một mật độ $g$ sao cho $\log g$ là một tổ hợp của các hàm có trung bình cho trước. Khi đó $-\int f \log g$ là cùng một số với mọi mật độ $f$ được xét, và $g$ có entropy lớn nhất. Nếu chỉ cho trước một khoảng thì $\log g$ là hằng số và $g$ là mật độ đều. Nếu $X \ge 0$ có trung bình $m$ cho trước thì $\log g$ là một đa thức bậc 1, và $g$ là mật độ mũ có trung bình $m$. Vậy entropy lớn nhất là $\log(em)$. @exr:gchn-interval và @exr:gchn-exponential yêu cầu bạn viết các chứng minh này.

::: example ex:gchn-waiting (Thời gian chờ)
Một công ty xe buýt chỉ cho biết thời gian chờ trung bình là 5 phút. Trong mọi phân phối trên $[0, \infty)$ có trung bình này, phân phối mũ có entropy lớn nhất, $\log(5e) = 3.765$. Phân phối đều trên $[0, 10]$ có entropy $\log 10 = 3.322$. Nếu công ty còn nói rằng không ai phải chờ quá 10 phút thì phân phối đều có entropy lớn nhất, và 3.322 là giá trị lớn nhất.
:::

::: pitfall pit:gchn-maximum (Điều mà định lý không nói)
Định lý so sánh các mật độ có một giới hạn cho mômen bậc hai. Định lý không nói rằng mọi biến có entropy lớn đều trông giống phân phối chuẩn. Phân phối đều trên $[0, 100]$ có entropy 6.644, lớn hơn entropy của $\mathcal{N}(0, 1)$, nhưng mômen bậc hai của phân phối đều này là 3333.
:::

::: check chk:gchn-maximum
1. Một điện áp có trung bình 0 và phương sai $\frac14$. Giá trị lớn nhất có thể của $h(X)$ là bao nhiêu?
2. Tính $D(\mathcal{N}(1, 1) \,\Vert\, \mathcal{N}(0, 1))$.
3. Vì sao chứng minh cần mômen bậc hai của $X$, nhưng không cần trung bình của $X$?
4. Trong mọi mật độ có $\mathbb{E} |X| = 1$, có một giá trị $h(X)$ lớn nhất không? Bạn sẽ thử mật độ nào?
:::
