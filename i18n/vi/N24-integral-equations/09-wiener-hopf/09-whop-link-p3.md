---
title: "Liên kết: bước đi ngẫu nhiên"
source: content/N24-integral-equations/09-wiener-hopf/09-whop-link-p3.md
source_hash: "9b489084"
translator: agent
reviewed_by: ""
---

Mục này nối các nhân tử của chương này với các bước đi ngẫu nhiên trong P3. Không có phần nào về sau phụ thuộc vào mục này.

## Lần đầu tiên ở phía trên điểm xuất phát {#sec:whop-link-walk link=P3}

Cho $X_1, X_2, \dots$ là các biến ngẫu nhiên thực độc lập có cùng mật độ $f$. Bước đi ngẫu nhiên $S_n = X_1 + \cdots + X_n$ xuất phát từ $S_0 = 0$. [[characteristic-function|Hàm đặc trưng]] của nó là $\mathbb{E}[e^{i\omega S_n}] = \varphi(\omega)^n$ với $\varphi = \hat f$. Theo ký hiệu của ta, $\varphi$ là biến đổi @eq:whop-transform của mật độ, với cùng dấu trong số mũ như trong P3 (@def:chf-characteristic).

Gọi $N$ là số $n \ge 1$ đầu tiên với $S_n > 0$, và $N = \infty$ nếu không có $n$ như vậy. Vào thời điểm nào thì bước đi lần đầu tiên ở phía trên điểm xuất phát, và khi đó nó ở độ cao bao nhiêu? Hàm
$$ \alpha(\omega) = \mathbb{E} \big[ \zeta^N e^{i\omega S_N} ; \, N < \infty \big] , \qquad 0 < \zeta < 1 , $$ {#eq:whop-walk}
chứa câu trả lời cho cả hai câu hỏi. Ở đây $\mathbb{E}[Y; A]$ là kỳ vọng của biến bằng $Y$ trên biến cố $A$ và bằng 0 ở ngoài $A$. Ta có thể hình dung rằng bước đi dừng lại ở mỗi bước với xác suất $1 - \zeta$, như trong @sec:whop-opening.

::: proposition prop:whop-walk (Các nhân tử của một bước đi ngẫu nhiên) {lean="none: dựa trên thm:whop-factorization"}
Với $0 < \zeta < 1$, ký hiệu $\sigma = 1 - \zeta\varphi$ có số vòng quấn 0, và các nhân tử của nó là
$$ \sigma_+(\omega) = 1 - \alpha(\omega) , \qquad \frac{1}{\sigma_-(\omega)} = \sum_{n=0}^\infty \zeta^n \, \mathbb{E} \big[ e^{i\omega S_n} ; \, N > n \big] . $$ {#eq:whop-walk-factors}
Hơn nữa,
$$ 1 - \mathbb{E} \big[ \zeta^N e^{i\omega S_N} ; \, N < \infty \big] = \exp \Big( {-\sum_{n=1}^\infty \frac{\zeta^n}{n} \, \mathbb{E} \big[ e^{i\omega S_n} ; \, S_n > 0 \big]} \Big) . $$ {#eq:whop-spitzer}
:::

::: proof
Vì $|\zeta\varphi| \le \zeta < 1$, các giá trị của $\sigma$ thuộc một hình tròn tâm 1 không chứa 0. Vậy $\kappa = 0$, và phân tích $\sigma = \sigma_- \sigma_+$ tồn tại. Gọi $Q(\omega)$ là tổng trong @eq:whop-walk-factors. Bước $X_{n+1}$ độc lập với $S_1, \dots, S_n$, và biến cố $N > n$ chỉ phụ thuộc vào các tổng này. Vậy
$$ \zeta\varphi(\omega) \, \zeta^n \, \mathbb{E} \big[ e^{i\omega S_n} ; N > n \big] = \zeta^{n+1} \, \mathbb{E} \big[ e^{i\omega S_{n+1}} ; N > n \big] , $$
và đây là tổng của phần với $N = n + 1$ và phần với $N > n + 1$:
$$ \zeta^{n+1} \, \mathbb{E} \big[ e^{i\omega S_{n+1}} ; N = n + 1 \big] + \zeta^{n+1} \, \mathbb{E} \big[ e^{i\omega S_{n+1}} ; N > n + 1 \big] . $$
Lấy tổng theo $n \ge 0$, ta được $\zeta\varphi Q = \alpha + Q - 1$, tức là $\sigma Q = 1 - \alpha$.

Khi $N = n$, giá trị $S_n$ dương, và phân phối của $S_n$ trên biến cố này có một mật độ. Vậy $\alpha$ là biến đổi của một hàm khả tích trên $(0, \infty)$ có tích phân không vượt quá $\zeta$. Do đó $1 - \alpha \in \mathcal{W}_+$. Khi $N > n$, ta có $S_n \le 0$, nên $Q \in \mathcal{W}_-$ với giới hạn 1. Từ $\sigma Q = 1 - \alpha$, ta được $\sigma_- Q = \frac{1 - \alpha}{\sigma_+}$. Vế trái thuộc $\mathcal{W}_-$ và vế phải thuộc $\mathcal{W}_+$, nên cả hai là hằng số, và hằng số này là 1. Đây là @eq:whop-walk-factors.

Với công thức cuối, ta dùng lôgarit. Chuỗi $\ell = -\sum_{n \ge 1} \frac1n (\zeta\varphi)^n$ hội tụ trong $\mathcal{W}$, và $e^\ell = \sigma$. Như trong chứng minh của @thm:whop-factorization, $\sigma_+$ là hàm mũ của phần của $\ell$ trên $(0, \infty)$. Hàm $\varphi^n$ là biến đổi của mật độ của $S_n$. Vậy phần của nó trên $(0, \infty)$ có biến đổi $\mathbb{E}[e^{i\omega S_n}; S_n > 0]$.
:::

Công thức @eq:whop-spitzer là một đồng nhất thức của Spitzer [@spitzer1956; @feller1971]. Vế trái hỏi về lần *đầu tiên* ở phía trên 0, và đây là một câu hỏi về toàn bộ đường đi. Vế phải chỉ cần phân phối của $S_n$ với từng $n$ riêng lẻ.

## Một quy luật không phụ thuộc vào mật độ {#sec:whop-link-symmetric}

Cho mật độ $f$ là hàm chẵn. Khi đó $\mathbb{P}(S_n > 0) = \frac12$ với mỗi $n$. Ta đặt $\omega = 0$ trong @eq:whop-spitzer. Số mũ là $-\frac12 \sum \frac{\zeta^n}{n} = \frac12 \log(1 - \zeta)$, nên
$$ \mathbb{E}[\zeta^N; \, N < \infty] = 1 - \sqrt{1 - \zeta} = \frac\zeta2 + \frac{\zeta^2}{8} + \frac{\zeta^3}{16} + \frac{5\zeta^4}{128} + \cdots $$
Vậy $\mathbb{P}(N = 1) = \frac12$, $\mathbb{P}(N = 2) = \frac18$ và $\mathbb{P}(N = 3) = \frac1{16}$ với *mỗi* mật độ chẵn. Khi $\zeta \to 1$, ta được $\mathbb{P}(N < \infty) = 1$. Đạo hàm của $1 - \sqrt{1 - \zeta}$ không bị chặn, nên kỳ vọng của $N$ là vô hạn.

Điều này giải thích thêm một lần nữa giá trị tại mép trong @sec:whop-opening. Hạt trong mục đó xuất phát tại $x = 0$ và đi tiếp với xác suất $\zeta = \frac34$. Số trung bình các lần đến của nó là $\sum_n \zeta^n \, \mathbb{P}(S_1, \dots, S_n > 0)$. Do tính đối xứng, số này bằng $\sum_n \zeta^n \, \mathbb{P}(N > n) = \frac{1}{\sigma_-(0)}$, và
$$ \frac{1}{\sigma_-(0)} = \frac{1 - \mathbb{E}[\zeta^N; \, N < \infty]}{1 - \zeta} = \frac{1}{\sqrt{1 - \zeta}} = 2 . $$
Các bước nhảy có thể có mật độ chẵn bất kỳ. Trong một phép thử với 300 000 hạt cho mỗi phân phối trong hai phân phối, số trung bình các lần đến là 1.9951 với mật độ $\frac12 e^{-|t|}$ và 1.9965 với các bước nhảy chuẩn. Sai số chuẩn của các trung bình này là khoảng 0.004.

Phương trình Milne là trường hợp $\zeta = 1$ của mô hình này. Một hạt ánh sáng xuất phát ở độ sâu $x$ và đi từ lần bị hấp thụ này đến lần bị hấp thụ tiếp theo thực hiện một bước đi ngẫu nhiên với mật độ $\frac12 E_1(|x|)$. Hạt rời khỏi ngôi sao với xác suất 1, nhưng số trung bình các bước của nó là vô hạn. Mối liên hệ giữa phương trình trên nửa đường thẳng và các bước đi ngẫu nhiên là chủ đề của một bài báo của Spitzer [@spitzer1957].
