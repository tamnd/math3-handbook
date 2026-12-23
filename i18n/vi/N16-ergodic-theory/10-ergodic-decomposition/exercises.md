---
title: "Bài tập"
source: content/N16-ergodic-theory/10-ergodic-decomposition/exercises.md
source_hash: "26d850f9"
translator: agent
reviewed_by: ""
---

::: exercise exr:edc-permutation {level=1}
Cho $T$ là hoán vị $1 \mapsto 2 \mapsto 1$, $3 \mapsto 4 \mapsto 5 \mapsto 3$ của năm điểm. Tìm mọi độ đo xác suất bất biến, và các phần ergodic của độ đo đều.
:::

::: exercise exr:edc-first-coordinate {level=1}
Cho $\mathcal{Y}$ là σ-đại số của tọa độ thứ nhất của hình vuông đơn vị với độ đo Lebesgue. Tính $\mathbb{E}[f \mid \mathcal{Y}]$ với $f(x, y) = (x + y)^2$.
:::

::: exercise exr:edc-partition {level=1}
Cho $\mathcal{Y}$ được sinh bởi một phân hoạch của $X$ thành các tập $A_1, \dots, A_r$ có độ đo dương. Tìm các độ đo có điều kiện của $\mathcal{Y}$.
:::

::: exercise exr:edc-rational-rotation {level=1}
Cho $\frac pq$ là một phân số tối giản. Tìm các phần ergodic của phép quay $Tx = x + \frac pq$. Chúng có phụ thuộc vào $p$ không?
:::

::: exercise exr:edc-point-mass {level=2}
Cho $X$ là một không gian chuẩn. Chứng minh rằng $\mu_x$ là một khối lượng điểm với hầu mọi $x$ khi và chỉ khi $\mathcal{Y} = \mathcal{B}$, sai khác các tập có độ đo không.
:::

::: exercise exr:edc-double-skew {level=2}
Tìm các phần ergodic của $T(x, y) = (x, y + 2x)$ trên xuyến. Trên đường tròn $x = \frac12$ ánh xạ $T$ làm gì, và vì sao điều này không thay đổi gì?
:::

::: exercise exr:edc-commute {level=2}
Chứng minh một mệnh đề đảo của @prop:edc-equivariance: cho $T$ khả nghịch, và cho $\mathbb{E}[f \mid \mathcal{Y}] \circ T = \mathbb{E}[f \circ T \mid \mathcal{Y}]$ hầu khắp nơi với mỗi hàm bị chặn $f$. Khi đó $\mathcal{Y}$ bất biến.
:::

::: exercise exr:edc-mixture {level=2}
Cho $T$ ergodic đối với hai độ đo khác nhau $\nu$ và $\nu'$, và cho $0 < a < 1$. Chứng minh rằng $T$ không ergodic đối với $a \nu + (1 - a) \nu'$.
:::

::: exercise exr:edc-common-factor {level=2}
Cho hai hệ khả nghịch rời nhau trên các không gian chuẩn có cùng một hệ khả nghịch $(Z, \zeta, R)$ trên một không gian chuẩn làm nhân tử. Chứng minh rằng mỗi tập đo được của $Z$ có độ đo $0$ hoặc $1$.
:::

::: exercise exr:edc-everywhere {level=3}
Cho $T$ là một ánh xạ liên tục của một không gian mêtric compact $K$. Giả sử với mỗi $f \in C(K)$ các trung bình $A_N f$ hội tụ tại mỗi điểm tới một hàm liên tục $f^*$. Tìm một độ đo xác suất $\mu_x$ cho mỗi $x \in K$ sao cho $x \mapsto \int f \, d\mu_x$ liên tục với mỗi $f \in C(K)$, mỗi $\mu_x$ là ergodic, và không có độ đo ergodic nào khác. Ánh xạ của @sec:edc-opening có thỏa mãn giả thiết không?
:::

::: exercise exr:edc-self {level=3}
Chứng minh rằng một hệ rời với chính nó khi và chỉ khi mỗi tập của $\mathcal{B}$ có độ đo $0$ hoặc $1$.
:::

::: exercise exr:edc-extremes {level=3}
Tính $\mu \times_{\mathcal{Y}} \mu$ với $\mathcal{Y} = \{\emptyset, X\}$ và với $\mathcal{Y} = \mathcal{B}$. Với những hệ nào thì hai phép nối này bằng nhau?
:::

::: exercise exr:edc-exchangeable {level=3}
Cho $\mu$ là một độ đo trên $\{0, 1\}^{\mathbb{N}}$ không thay đổi dưới các hoán vị hữu hạn của các vị trí. Chứng minh rằng phép dịch bảo toàn $\mu$, và tìm các phần ergodic của nó. Với những $\mu$ nào như vậy thì phép dịch là ergodic? Có phải mọi độ đo ergodic của phép dịch đều thuộc loại này không?
:::

::: exercise exr:edc-adjoint {level=3}
Cho $H$ là một hàm đo được bị chặn trên $X \times X$. Tìm toán tử liên hợp của toán tử $f \mapsto H * f$ của $L^2(\mu)$.
:::

::: exercise exr:edc-entropy {level=3}
Chứng minh @prop:edc-entropy. Gợi ý: chỉ ra với một phân hoạch hữu hạn $\xi$ rằng $n \, h_\mu(T, \xi) \le H(\xi_0^{n-1} \mid \mathcal{I}) \le H(\xi_0^{n-1})$. Các trung bình của $1_A(T^j x)$ trên $j \ge n$ xác định $\mathbb{E}[1_A \mid \mathcal{I}]$.
:::

::: exercise exr:edc-choquet {level=4 source=phelps2001}
Định lý Choquet: cho $M$ là một tập con lồi compact mêtric hóa được của một không gian lồi địa phương, và cho $\mu \in M$. Khi đó có một độ đo xác suất $P$ trên các điểm cực biên của $M$ sao cho $\varphi(\mu) = \int \varphi \, dP$ với mỗi phiếm hàm tuyến tính liên tục $\varphi$. Xét một ánh xạ liên tục của một không gian mêtric compact. Hãy dùng định lý này để chứng minh theo cách thứ hai rằng mỗi độ đo bất biến của ánh xạ đó là một trung bình của các độ đo ergodic.
:::

::: exercise exr:edc-zero-entropy {level=4 source=furstenberg1967}
Chứng minh rằng một hệ có entropy $0$ rời với mỗi phép dịch Bernoulli hai phía có hữu hạn ký hiệu. Gợi ý: cho $\xi$ là một phân hoạch hữu hạn của không gian thứ nhất, và $\eta$ là phân hoạch của phép dịch theo ký hiệu $y_0$. So sánh $H(\xi_0^{n-1} \vee \eta_0^{n-1})$ với $n H(\eta)$.
:::

::: exercise exr:edc-cat-grid {level=2 compute=true}
Với $N \le 60$ hãy tìm các chu trình của ánh xạ con mèo trên các cặp modulo $N$. Một chu trình có độ dài đầy đủ nếu độ dài của nó là cấp của ma trận modulo $N$. Tỉ lệ các điểm nằm trên các chu trình có độ dài đầy đủ là bao nhiêu? Với những $N$ nào thì mọi điểm, trừ một điểm, đều nằm trên các chu trình như vậy?
:::

::: exercise exr:edc-lean {level=2 lean=true}
Chứng minh trong Lean với Mathlib: nếu $T$ bảo toàn độ đo hữu hạn $\mu$ và $\mu(B \cap T^{-1}B) = \mu(B)$, thì $T^{-1}B = B$, sai khác một tập có độ đo không.
:::

## Cùng trao đổi

Một công ty đo thời gian trung bình mà một khách hàng ở lại trong cửa hàng của công ty. Kết quả là $20$ phút, tính trên mọi khách hàng. Một người bạn nói: “Theo định lý ergodic, mỗi khách hàng ở lại trung bình $20$ phút, nếu ta theo dõi người đó đủ lâu.” Định lý nói gì, và trước tiên bạn hỏi gì?
