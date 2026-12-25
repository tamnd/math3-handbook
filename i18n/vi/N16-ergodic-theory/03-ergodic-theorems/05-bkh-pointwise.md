---
title: "Định lý ergodic từng điểm"
source: content/N16-ergodic-theory/03-ergodic-theorems/05-bkh-pointwise.md
source_hash: "3cf40013"
translator: agent
reviewed_by: ""
---

Ta có một giới hạn trong $L^2$, một ứng viên cho giới hạn tại một điểm, và một cận cho trung bình lớn nhất. Định lý sau ghép chúng lại với nhau. Phần lớn các chương sau dùng nó.

::: theorem thm:bkh-birkhoff (Định lý ergodic từng điểm)
Cho $(X, \mathcal{B}, \mu, T)$ là một hệ và $f \in L^1(\mu)$. Khi đó
$$ A_N f(x) \to \mathbb{E}[f \mid \mathcal{I}](x) \quad \text{với hầu mọi } x , \qquad \text{và} \qquad \lVert A_N f - \mathbb{E}[f \mid \mathcal{I}] \rVert_1 \to 0 . $$ {#eq:bkh-birkhoff}
:::

Đây là **định lý ergodic từng điểm** của Birkhoff. Ánh xạ không nhất thiết khả nghịch, không gian không nhất thiết là chuẩn, và hệ không nhất thiết là ergodic.

::: proof
Ta có thể coi $f$ là thực. Cho $g$ là một phiên bản của $\mathbb{E}[f \mid \mathcal{I}]$ đo được theo $\mathcal{I}$ và hữu hạn tại mỗi điểm. Theo @lem:bkh-invariant $g \circ T = g$ khắp nơi, nên $A_N g = g$. Ta thay $f$ bởi $f - g$. Với $f$ mới này, có $\mathbb{E}[f \mid \mathcal{I}] = 0$, ta phải chứng minh rằng $A_N f \to 0$.

*Hầu mọi điểm.* Cho $\varepsilon > 0$ và $F = \{ x : \limsup_N A_N f(x) > \varepsilon \}$. Từ
$$ A_N f(Tx) = \frac{N + 1}{N} A_{N+1} f(x) - \frac{f(x)}{N} $$
ta thấy rằng giới hạn trên tại $Tx$ và tại $x$ bằng nhau. Vậy $T^{-1}F = F$, tức là $F \in \mathcal{I}$.

Áp dụng @thm:bkh-maximal cho $f' = (f - \varepsilon) 1_F$. Vì $F$ là bất biến, $A_N f' = 1_F \cdot (A_N f - \varepsilon)$. Hàm này là $0$ bên ngoài $F$, và tại mỗi điểm của $F$ nó dương với một $N$ nào đó. Vậy tập $E$ của định lý là $F$, và
$$ 0 \le \int_F (f - \varepsilon) \, d\mu = \int_F \mathbb{E}[f \mid \mathcal{I}] \, d\mu - \varepsilon \mu(F) = - \varepsilon \mu(F) . $$
Do đó $\mu(F) = 0$. Lấy $\varepsilon = 1, \frac12, \frac13, \dots$ ta được $\limsup_N A_N f \le 0$ hầu khắp nơi. Cũng vậy, $-f$ cho $\liminf_N A_N f \ge 0$ hầu khắp nơi.

*Sự hội tụ trong $L^1$.* Trở lại với $f$ ban đầu. Với $K > 0$ đặt $f_K = f$ ở những chỗ $\lvert f \rvert \le K$ và $f_K = 0$ ở những chỗ khác. Ánh xạ $T$ bảo toàn tích phân, nên $\lVert A_N(f - f_K) \rVert_1 \le \lVert f - f_K \rVert_1$. Kỳ vọng có điều kiện là một toán tử co của $L^1$ (@prop:cexp-contraction). Do đó
$$ \lVert A_N f - \mathbb{E}[f \mid \mathcal{I}] \rVert_1 \le 2 \lVert f - f_K \rVert_1 + \lVert A_N f_K - \mathbb{E}[f_K \mid \mathcal{I}] \rVert_1 . $$
Với $K$ cố định, hàm cuối cùng dần tới $0$ hầu khắp nơi theo phần thứ nhất, và nó có giá trị tuyệt đối nhiều nhất $2K$. Theo định lý hội tụ bị trội, chuẩn của nó dần tới $0$. Vậy giới hạn trên của vế trái nhiều nhất là $2 \lVert f - f_K \rVert_1$, và số này dần tới $0$ khi $K \to \infty$.
:::

@fig:bkh-pointwise cho thấy định lý này với ánh xạ nhân đôi.

::: figure fig:bkh-pointwise {fig=n16-bkh-pointwise width=0.95}
Các trung bình $A_N f$ của $f = 1_{[0, 1/2)}$ dọc theo hai mươi quỹ đạo của ánh xạ nhân đôi, với $N$ trên thang lôgarit. Tất cả đều tiến gần tới $\frac12$, mỗi quỹ đạo vào những thời điểm riêng của nó.
:::

Hệ này là ergodic, và hầu mọi quỹ đạo có chung một giới hạn. Ví dụ sau có hai giới hạn.

::: example ex:bkh-two-parts (Hai phần ergodic)
Cho $T$ đưa mỗi nửa của $[0, 1)$ vào chính nó bằng phép nhân đôi: $Tx = 2x \bmod \frac12$ trên $[0, \frac12)$ và $Tx = \frac12 + \big( 2(x - \frac12) \bmod \frac12 \big)$ trên $[\frac12, 1)$. Mỗi nửa mang một bản sao của ánh xạ nhân đôi, thu nhỏ theo tỉ lệ $\frac12$. Vậy $T$ bảo toàn $m$, và một tập bất biến gặp mỗi nửa theo một tập không hoặc theo hầu hết nửa ấy. Sai khác các tập không, $\mathcal{I}$ gồm $\emptyset$, hai nửa và $[0, 1)$. Kỳ vọng có điều kiện là trung bình trên nửa chứa $x$. Với $f(x) = x^2$ điều này cho
$$ \begin{gathered} \lim_{N \to \infty} A_N f(x) = 2 \int_0^{1/2} t^2 \, dt = \frac{1}{12} \ \text{ với hầu mọi } x < \tfrac12 , \\ 2 \int_{1/2}^{1} t^2 \, dt = \frac{7}{12} \ \text{ với hầu mọi } x \ge \tfrac12 . \end{gathered} $$
Tích phân của $f$ trên toàn bộ không gian là $\frac13$, và không quỹ đạo điển hình nào có trung bình này (@fig:bkh-two-parts).
:::

::: figure fig:bkh-two-parts {fig=n16-bkh-two-parts width=0.95}
Hệ của @ex:bkh-two-parts. Trái: ánh xạ. Phải: các trung bình của $x^2$ dọc theo năm quỹ đạo trong mỗi nửa, với các giới hạn $\frac{1}{12}$ và $\frac{7}{12}$. Đường nét đứt là tích phân $\frac13$.
:::

Chương 10 cho thấy rằng ví dụ này là điển hình. Mỗi hệ chuẩn được ghép từ các phần ergodic, và giới hạn của $A_N f$ tại $x$ là tích phân của $f$ trên phần chứa $x$.

::: pitfall pit:bkh-null-set (Mỗi $f$ có tập không của riêng nó)
Với mỗi $f$, định lý cho ta một tập không, chứ không nói rằng mọi $f$ có chung một tập không. Cho $x$ là một điểm của $[0, 1)$ và cho $f$ là hàm chỉ thị của quỹ đạo của nó dưới ánh xạ nhân đôi. Quỹ đạo là đếm được, nên $\int f \, dm = 0$. Nhưng $A_N f(x) = 1$ với mọi $N$. Vậy mỗi điểm là ngoại lệ với một $f$ nào đó. Với đếm được hàm, ta chỉ cần một tập không, vì một hợp đếm được các tập không là một tập không.
:::

::: check chk:bkh-pointwise
1. Cho $T$ là một hoán vị của một tập hữu hạn, trong đó các điểm có cùng độ đo. Khi đó @thm:bkh-birkhoff nói gì?
2. Chứng minh có dùng @thm:bkh-von-neumann không?
3. Cho $f \ge 0$ khả tích. Chứng minh rằng $\int f \, d\mu = 0$ nếu $\mathbb{E}[f \mid \mathcal{I}] = 0$ hầu khắp nơi.
:::
