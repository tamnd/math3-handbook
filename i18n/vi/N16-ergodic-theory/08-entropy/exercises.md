---
title: "Bài tập"
source: content/N16-ergodic-theory/08-entropy/exercises.md
source_hash: "34a20d8b"
translator: agent
reviewed_by: ""
---

::: exercise exr:kse-dyadic {level=1}
Tính $H(\frac12, \frac14, \frac18, \frac18)$ theo bit. Hãy đặt các câu hỏi có câu trả lời là có hoặc không để tìm ô của một điểm. Trung bình bạn cần bao nhiêu câu hỏi, nếu bạn hỏi khéo?
:::

::: exercise exr:kse-permutation {level=1}
Cho $X$ là một tập hữu hạn và $T$ là một hoán vị của $X$ bảo toàn độ đo xác suất $\mu$. Chứng minh rằng $h_\mu(T) = 0$.
:::

::: exercise exr:kse-die {level=1}
Entropy của phép dịch ứng với một con xúc xắc cân đối là bao nhiêu, theo nat và theo bit? Bao nhiêu lần tung một đồng xu cân đối mang lượng thông tin của $1000$ lần gieo con xúc xắc?
:::

::: exercise exr:kse-largest {level=1}
Trong các phân hoạch có $k$ ô, những phân hoạch nào có entropy lớn nhất? Trong các phân hoạch có ba ô, những phân hoạch nào có entropy lớn nhất, nếu một ô phải có độ đo $\frac12$?
:::

::: exercise exr:kse-refines {level=2}
Cho $\xi$ và $\eta$ là các phân hoạch hữu hạn. Từ @eq:kse-conditional-sum, chứng minh rằng $H(\xi \mid \eta) = 0$ khi và chỉ khi $\eta$ làm mịn $\xi$ sai khác các tập không.
:::

::: exercise exr:kse-metric {level=2}
Chứng minh rằng $d(\xi, \eta) = H(\xi \mid \eta) + H(\eta \mid \xi)$ là một mêtric trên các phân hoạch hữu hạn, nếu ta đồng nhất các phân hoạch bằng nhau sai khác các tập không. Chứng minh rằng $\lvert h_\mu(T, \xi) - h_\mu(T, \eta) \rvert \le d(\xi, \eta)$.
:::

::: exercise exr:kse-small-generator {level=2}
Cho $\xi$ là một phân hoạch sinh có $k$ ô. Chứng minh rằng $h_\mu(T) \le \log k$. Chứng minh rằng dấu bằng xảy ra khi và chỉ khi mỗi ô của $\xi_0^{n-1}$ có độ đo $k^{-n}$, với mỗi $n$.
:::

::: exercise exr:kse-diagonal {level=2}
Cho $T(x, y) = (2x, 3y)$ trên $\mathbb{T}^2$. Tính $h_m(T)$.
:::

::: exercise exr:kse-markov-zero {level=2}
Tìm mọi phép dịch Markov có hai trạng thái, có một phân phối dừng dương và có entropy $0$.
:::

::: exercise exr:kse-affine {level=3}
Cho $\mu$ và $\nu$ là các độ đo xác suất mà $T$ bảo toàn, cho $0 < a < 1$, và đặt $\lambda = a\mu + (1 - a)\nu$. Chứng minh rằng $h_\lambda(T) = a \, h_\mu(T) + (1 - a) \, h_\nu(T)$. Gợi ý: so sánh $H_\lambda(\xi)$ với $a H_\mu(\xi) + (1 - a) H_\nu(\xi)$ từ cả hai phía.
:::

::: exercise exr:kse-zero {level=3}
Cho $H(\xi) < \infty$. Chứng minh rằng $h_\mu(T, \xi) = 0$ khi và chỉ khi mỗi ô của $\xi$ thuộc $\xi_1^\infty$, sai khác một tập có độ đo không. Suy ra rằng nếu $h_\mu(T) = 0$, thì mỗi $B \in \mathcal{B}$ bằng một tập $T^{-1}C$ với $C \in \mathcal{B}$, sai khác một tập có độ đo không.
:::

::: exercise exr:kse-not-continuous {level=3}
Cho $\sigma$ là phép dịch trên $\Sigma_2$. Tìm các độ đo $\mu_j \in M(\Sigma_2, \sigma)$ hội tụ yếu tới một độ đo $\mu$ sao cho $h_{\mu_j}(\sigma)$ không hội tụ tới $h_\mu(\sigma)$. Chứng minh rằng $\limsup_j h_{\mu_j}(\sigma) \le h_\mu(\sigma)$ đúng trong mọi trường hợp.
:::

::: exercise exr:kse-skew {level=3}
Cho $T(x, y) = (x + \alpha, y + x)$ trên $\mathbb{T}^2$. Chứng minh rằng $h_m(T) = 0$. Gợi ý: đếm các ô của $\xi_0^{n-1}$, trong đó $\xi$ là một phân hoạch thành các hình vuông.
:::

::: exercise exr:kse-typical {level=3}
Chứng minh @cor:kse-typical.
:::

::: exercise exr:kse-abramov {level=4 source=abramov1959}
Chứng minh công thức Abramov @eq:kse-abramov cho một hệ ergodic khả nghịch trên một không gian chuẩn và $\mu(A) > 0$. Gợi ý: lấy một phân hoạch của $A$ biết được thời gian quay lại, và so sánh các từ của $T_A$ với các từ của $T$.
:::

::: exercise exr:kse-krieger {level=4 source=krieger1970}
Cho hệ là ergodic, khả nghịch và không có nguyên tử. Cho $\eta$ là một phân hoạch hữu hạn với $h_\mu(T, \eta) < \log k$, và cho $\varepsilon > 0$. Hãy dựng một phân hoạch $\xi$ có $k$ ô và một số $N$ sao cho $\eta$ có entropy có điều kiện nhỏ hơn $\varepsilon$ theo phân hoạch mịn chung của các $T^{-j}\xi$ với $\lvert j \rvert \le N$. Suy ra rằng $h_\mu(T, \xi) > h_\mu(T, \eta) - \varepsilon$. Gợi ý: dùng @thm:prc-rokhlin, và mã hóa các từ điển hình của $\eta$ bằng $k$ ký hiệu và một dấu mốc.
:::

::: exercise exr:kse-text {level=2 compute=true}
Ước lượng entropy trên mỗi chữ cái của một văn bản tiếng Anh, bằng @alg:kse-block-entropy và bằng các thời gian quay lại. Hãy dùng một văn bản có khoảng $30000$ ký hiệu, gồm $26$ chữ cái và dấu cách. Vì sao hai ước lượng khác nhau, và bạn tin ước lượng nào với $n = 8$?
:::

::: exercise exr:kse-lean {level=2 lean=true}
Chứng minh trong Lean với Mathlib rằng một vectơ xác suất $p$ có $k$ thành phần thỏa mãn $H(p) \le \log k$. Hàm $\phi$ là `Real.negMulLog`.
:::

## Cùng trao đổi

Một chương trình nén một tệp gồm $10^6$ byte xuống còn $4 \cdot 10^5$ byte. Một người bạn nói: “Vậy entropy của tệp này là $3.2$ bit trên mỗi byte.” Một tệp riêng lẻ có entropy không? Việc nén này cho thấy điều gì, và không cho thấy điều gì?
