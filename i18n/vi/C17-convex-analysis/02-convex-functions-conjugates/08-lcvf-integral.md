---
title: "Phiếm hàm tích phân"
source: content/C17-convex-analysis/02-convex-functions-conjugates/08-lcvf-integral.md
source_hash: "1e1c3db2"
translator: agent
reviewed_by: ""
---

Entropy của một mật độ xác suất $u$ trên $[0, 1]$ là $\int_0^1 u \log u \, d\omega$. Nó được dựng từ hàm lồi $\xi \log \xi$, với hàm liên hợp $e^{\eta - 1}$. Hàm liên hợp của entropy có phải là $\int_0^1 e^{v - 1} \, d\omega$ không? Trong mục này ta chứng minh rằng liên hợp của một tích phân là tích phân của hàm liên hợp, dưới các giả thiết thích hợp với nhiều ví dụ.

## Khung làm việc

Cho $(\Omega, \mathcal{A}, \mu)$ là một không gian độ đo hữu hạn, $m \ge 1$, và $1 \le p < \infty$. Cho $q = \frac{p}{p - 1}$, với $q = \infty$ khi $p = 1$. Viết $L^p$ và $L^q$ cho các không gian $L^p(\mu; \mathbb{R}^m)$ và $L^q(\mu; \mathbb{R}^m)$. Theo bất đẳng thức Hölder, dạng $\langle u, v \rangle = \int u \cdot v \, d\mu$ có nghĩa, và nó làm cho $(L^p, L^q)$ thành một cặp đối ngẫu: với $u \ne 0$, ánh xạ bị chặn $v = u / (1 + \lvert u \rvert)$ cho $\langle u, v \rangle > 0$, và tương tự với $v \ne 0$. Theo @thm:refl-lp-dual và @thm:refl-l1-dual, áp dụng cho từng tọa độ, $L^q$ là đối ngẫu của $L^p$ theo chuẩn, nên $\Gamma_0(L^p)$ là như nhau đối với chuẩn và đối với $\sigma(L^p, L^q)$. Vì $\mu$ hữu hạn, $L^p$ và $L^q$ chứa các ánh xạ đo được bị chặn.

Hàm dưới dấu tích phân $\varphi \colon \Omega \times \mathbb{R}^m \to (-\infty, +\infty]$ thỏa mãn một trong hai giả thiết.

- (H1) $\varphi(\omega, \xi) = \varphi_0(\xi)$ với một $\varphi_0 \in \Gamma_0(\mathbb{R}^m)$.
- (H2) Với mỗi $\xi$, hàm $\varphi(\cdot, \xi)$ đo được và khả tích, và với mỗi $\omega$, hàm $\varphi(\omega, \cdot)$ hữu hạn và lồi.

Hàm liên hợp của hàm dưới dấu tích phân là $\varphi^*(\omega, \eta) = \sup_\xi (\xi \cdot \eta - \varphi(\omega, \xi))$.

::: definition def:lcvf-integral-functional (Phiếm hàm tích phân lồi) {lean="none: phát biểu được để lại cho một lượt làm sau"}
Với một ánh xạ đo được $u \colon \Omega \to \mathbb{R}^m$, cho $\alpha(\omega) = \varphi(\omega, u(\omega))$. Tích phân của nó là $+\infty$ nếu $\int \alpha_+ \, d\mu = \infty$, và là $\int \alpha_+ \, d\mu - \int \alpha_- \, d\mu \in [-\infty, \infty)$ trong trường hợp còn lại. **Phiếm hàm tích phân lồi** của $\varphi$ là $I_\varphi(u) = \int \varphi(\omega, u(\omega)) \, d\mu(\omega)$ trên $L^p$, và $I_{\varphi^*}$ trên $L^q$ được định nghĩa theo cùng cách đó.
:::

Vậy giá trị là $+\infty$ khi cả hai phần có tích phân vô hạn. Các tích phân có nghĩa, vì $\alpha$ đo được.

- Với giả thiết (H1), $\varphi_0$ và $\varphi_0^*$ có các tập mức dưới đóng, nên chúng là các hàm Borel.
- Với giả thiết (H2), mỗi $\varphi(\omega, \cdot)$ lồi và hữu hạn trên $\mathbb{R}^m$, nên nó liên tục. Lấy các ánh xạ đo được $u_k$ chỉ nhận hữu hạn giá trị và hội tụ tới $u$ tại mỗi điểm. Nếu $u_k = \xi_j$ trên $A_j$, thì $\varphi(\omega, u_k(\omega)) = \sum_j 1_{A_j}(\omega) \varphi(\omega, \xi_j)$ đo được. Theo tính liên tục theo $\xi$, các hàm này hội tụ tới $\alpha$, nên $\alpha$ đo được.
- Với giả thiết (H2), $\varphi^*(\omega, \eta) = \sup_{\xi \in \mathbb{Q}^m} (\xi \cdot \eta - \varphi(\omega, \xi))$ theo tính liên tục. Vậy $\varphi^*(\cdot, v(\cdot))$ là supremum của một họ đếm được các hàm đo được.

Phần âm khả tích trong phần lớn các trường hợp. Với giả thiết (H1), một cận dưới afin $\xi \cdot a - c$ của $\varphi_0$ cho $\varphi_0(u) \ge -\lvert a \rvert \lvert u \rvert - c$, nên $I_\varphi > -\infty$, và theo cùng cách đó $I_{\varphi^*} > -\infty$. Với giả thiết (H2), chọn $\xi = 0$ ta được $\varphi^*(\omega, \eta) \ge -\varphi(\omega, 0)$, nên lại có $I_{\varphi^*} > -\infty$. Nhưng $I_\varphi$ có thể nhận giá trị $-\infty$. Trên $\Omega = [0, 1]$ với $p = 1$, cho $\varphi(\omega, \xi) = -\omega^{-1/2} \xi$ và $u(\omega) = \omega^{-1/2}$. Khi đó $u \in L^1$ và $\varphi(\omega, u(\omega)) = -\omega^{-1}$, nên $I_\varphi(u) = -\infty$.

## Hàm liên hợp của một phiếm hàm tích phân

::: theorem thm:lcvf-integral-conjugate (Hàm liên hợp của một phiếm hàm tích phân) {lean="none: phát biểu được để lại cho một lượt làm sau"}
Cho $\varphi$ thỏa mãn (H1) hoặc (H2).

1. Với mỗi $v \in L^q$, $(I_\varphi)^*(v) = I_{\varphi^*}(v)$, trong đó liên hợp được lấy đối với cặp đối ngẫu $(L^p, L^q)$.
2. Nếu $I_{\varphi^*}(v_0) < \infty$ với một $v_0 \in L^q$ nào đó, thì $I_\varphi \in \Gamma_0(L^p)$, và $I_\varphi = (I_{\varphi^*})^*$. Với giả thiết (H1), một $v_0$ như vậy luôn tồn tại.
:::

::: proof
Kế hoạch: bất đẳng thức $\le$ là bất đẳng thức Fenchel-Young tại mỗi điểm. Với $\ge$, tại mỗi điểm ta lấy giá trị tốt nhất trong hữu hạn giá trị hằng, rồi lấy giới hạn bằng hội tụ đơn điệu.

Cố định $v \in L^q$. Với $\le$, ta có thể giả sử $I_{\varphi^*}(v) < \infty$. Khi đó $\varphi^*(\cdot, v)$ khả tích, vì phần âm của nó khả tích. Với $u \in L^p$, bất đẳng thức Fenchel-Young tại mỗi điểm cho $\varphi(\omega, u(\omega)) \ge u(\omega) \cdot v(\omega) - \varphi^*(\omega, v(\omega))$. Vế phải khả tích, nên $I_\varphi(u) > -\infty$. Nếu $I_\varphi(u) < \infty$, ta lấy tích phân và được $\langle u, v \rangle - I_\varphi(u) \le I_{\varphi^*}(v)$. Nếu $I_\varphi(u) = \infty$, vế trái là $-\infty$. Vậy $(I_\varphi)^*(v) \le I_{\varphi^*}(v)$.

Với $\ge$, ta cần một tập đếm được $\{ \xi_1, \xi_2, \dots \}$ với $\varphi^*(\omega, \eta) = \sup_k (\xi_k \cdot \eta - \varphi(\omega, \xi_k))$ và $\varphi(\omega, \xi_k)$ hữu hạn. Với giả thiết (H2), ta lấy một cách đánh số $\mathbb{Q}^m$. Với giả thiết (H1), ta lấy các $\xi_k$ sao cho các điểm $(\xi_k, \varphi_0(\xi_k))$ trù mật trong đồ thị của $\varphi_0$ trên $\operatorname{dom} \varphi_0$. Một tập con của $\mathbb{R}^{m+1}$ có một tập con đếm được trù mật, nên các điểm này tồn tại. Chúng xấp xỉ mỗi $\xi \in \operatorname{dom} \varphi_0$ cùng với giá trị $\varphi_0(\xi)$, nên supremum trên chúng là $\varphi_0^*$.

Cho $a_k(\omega) = \xi_k \cdot v(\omega) - \varphi(\omega, \xi_k)$, một hàm khả tích, và $\psi_N = \max_{k \le N} a_k$. Cho $k_N(\omega)$ là $k \le N$ nhỏ nhất với $a_k(\omega) = \psi_N(\omega)$. Tập $\{ k_N = j \}$ là tập mà ở đó $a_j > a_i$ với $i < j$ và $a_j \ge a_i$ với $j < i \le N$, nên nó đo được. Đặt $u_N(\omega) = \xi_{k_N(\omega)}$. Ánh xạ này nhận hữu hạn giá trị trên các tập đo được, nên $u_N \in L^p$. Ngoài ra $\varphi(\cdot, u_N) = \sum_{j \le N} 1_{\{ k_N = j \}} \varphi(\cdot, \xi_j)$ khả tích, và $u_N \cdot v - \varphi(\cdot, u_N) = \psi_N$. Vậy
$$ (I_\varphi)^*(v) \ge \langle u_N, v \rangle - I_\varphi(u_N) = \int \psi_N \, d\mu . $$
Các hàm $\psi_N - \psi_1 \ge 0$ tăng tới $\varphi^*(\cdot, v) - \psi_1$. Theo [[monotone-convergence-theorem|định lý hội tụ đơn điệu]] (@thm:mct-monotone), $\int \psi_N \, d\mu \to \int \psi_1 \, d\mu + \int (\varphi^*(\cdot, v) - \psi_1) \, d\mu = I_{\varphi^*}(v)$. Điều này đúng cả khi giới hạn là $+\infty$. Vậy $(I_\varphi)^*(v) \ge I_{\varphi^*}(v)$.

Với phần 2, cho $\beta(\omega) = \varphi^*(\omega, v_0(\omega))$, một hàm khả tích. Fenchel-Young cho $\tilde\varphi(\omega, \xi) = \varphi(\omega, \xi) - \xi \cdot v_0(\omega) + \beta(\omega) \ge 0$, và $I_\varphi(u) = I_{\tilde\varphi}(u) + \langle u, v_0 \rangle - \int \beta \, d\mu$. Số hạng ở giữa liên tục trên $L^p$. Vậy chỉ cần chứng minh rằng $I_{\tilde\varphi}$ nửa liên tục dưới theo chuẩn. Cho $u_k \to u$ trong $L^p$, và chuyển sang một dãy con mà dọc theo nó $I_{\tilde\varphi}(u_k)$ dần tới $\liminf_k I_{\tilde\varphi}(u_k)$. Một dãy con của dãy con này hội tụ tại hầu mọi điểm (@prop:lsp-riesz-subsequence). Mỗi $\varphi(\omega, \cdot)$ nửa liên tục dưới, và [[fatou-lemma|bổ đề Fatou]] (@thm:mct-fatou) cho $I_{\tilde\varphi}(u) \le \liminf_k I_{\tilde\varphi}(u_k)$. Hàm dưới dấu tích phân lồi theo $\xi$, và $I_\varphi > -\infty$, nên $I_\varphi$ lồi. Nó chính thường, vì $I_\varphi(0) < \infty$ dưới (H2), và $I_\varphi(\xi_1) < \infty$ với ánh xạ hằng $\xi_1$ dưới (H1). Vậy $I_\varphi \in \Gamma_0(L^p)$, và $I_\varphi = (I_\varphi)^{**} = (I_{\varphi^*})^*$ theo phần 1 và @thm:lcvf-fenchel-moreau. Với giả thiết (H1), lấy $v_0$ là hằng, bằng một điểm của $\operatorname{dom} \varphi_0^*$.
:::

Ví dụ $\varphi(\omega, \xi) = -\omega^{-1/2} \xi$ ở trên cho thấy phần 2 cần có một $v_0$ nào đó. Ở đây $\varphi^*(\omega, \eta)$ bằng $0$ với $\eta = -\omega^{-1/2}$ và bằng $+\infty$ trong trường hợp còn lại. Không $v \in L^\infty$ nào bằng $-\omega^{-1/2}$ hầu khắp nơi, nên $I_{\varphi^*} \equiv +\infty$. Phiếm hàm $I_\varphi$ không nửa liên tục dưới. Với một $w$ bị chặn, giá trị $I_\varphi(w)$ hữu hạn. Nhưng $w + \frac1k u \to w$ trong $L^1$ với $u = \omega^{-1/2}$, và $I_\varphi(w + \frac1k u) = -\infty$ với mỗi $k$.

::: example ex:lcvf-entropy (Entropy)
Cho $\Omega = [0, 1]$ với độ đo Lebesgue, $p = 1$, và $\varphi_0(\xi) = \xi \log \xi$, với $0 \log 0 = 0$ và $+\infty$ khi $\xi < 0$. Đây là (H1), và $\varphi_0^*(\eta) = e^{\eta - 1}$. Vậy hàm liên hợp của entropy $I_\varphi(u) = \int_0^1 u \log u \, d\omega$ là $\int_0^1 e^{v - 1} \, d\omega$ trên $L^\infty$. Với $v = 1$ trên $[0, \frac12]$ và $v = 0$ ở các điểm khác, nó là $\frac12 (1 + e^{-1}) = 0.6839$. Hàm $u$ tốt nhất là $e^{v - 1}$ tại mỗi điểm, tức là $1$ trên $[0, \frac12]$ và $e^{-1}$ ở các điểm khác. Với mật độ $u = 2$ trên $[0, \frac12]$ và $0$ ở các điểm khác, entropy là $I_\varphi(u) = \log 2 = 0.6931$.
:::

## Hàm dưới dấu tích phân chuẩn tắc

Cả hai giả thiết đều không bao gồm một ràng buộc thay đổi theo $\omega$, chẳng hạn $\varphi(\omega, \xi) = \iota_{[-r(\omega), r(\omega)]}(\xi)$ với $m = 1$ và một hàm đo được $r \ge 0$. Các hàm dưới dấu tích phân chuẩn tắc bao gồm trường hợp này. Một hàm $f \colon \Omega \times \mathbb{R}^m \to \overline{\mathbb{R}}$ là một hàm dưới dấu tích phân chuẩn tắc nếu ánh xạ $\omega \mapsto \operatorname{epi} f(\omega, \cdot)$ đo được và có giá trị là các tập đóng [@rockafellar1998, Def. 14.27]. Khi đó $f(\cdot, u(\cdot))$ đo được với $u$ đo được [@rockafellar1998, Prop. 14.28], và $f^*$ lại là một hàm dưới dấu tích phân chuẩn tắc [@rockafellar1998, Thm. 14.50]. Rockafellar đã chứng minh kết quả sau [@rockafellar1968, Thm. 2], và ta chỉ phát biểu nó mà không chứng minh.

Cho $L$ và $L^*$ là các không gian các ánh xạ đo được $\Omega \to \mathbb{R}^m$, đối ngẫu với nhau qua $\int u \cdot v \, d\mu$. Giả sử cả hai phân tích được: mỗi không gian chứa các ánh xạ đo được bị chặn và triệt tiêu ngoài một tập có độ đo hữu hạn. Mỗi không gian cũng chứa $1_E u$ với mỗi $u$ thuộc nó và mỗi $E$ có độ đo hữu hạn. Cho $f$ là một hàm dưới dấu tích phân lồi chuẩn tắc với $f(\cdot, u(\cdot))$ khả tích với ít nhất một $u \in L$, và $f^*(\cdot, v(\cdot))$ khả tích với ít nhất một $v \in L^*$. Khi đó $I_f$ trên $L$ và $I_{f^*}$ trên $L^*$ là các hàm lồi chính thường, và mỗi hàm là hàm liên hợp của hàm kia. Bài báo dùng một dạng cũ hơn của định nghĩa hàm dưới dấu tích phân lồi chuẩn tắc. Phần bình luận của Chương 14 trong @rockafellar1998 kể các dạng này đã được thống nhất với nhau ra sao.

Các không gian $L^p$ và $L^q$ phân tích được, và $u = 0$, $v = 0$ cho các hàm khả tích trong trường hợp khoảng thay đổi. Vậy hàm chỉ của tập $\{ u \in L^p : \lvert u \rvert \le r \text{ hầu khắp nơi} \}$ có hàm liên hợp $\int r \lvert v \rvert \, d\mu$ trên $L^q$.

::: check chk:lcvf-integral
(a) Cho $\varphi_0(\xi) = \frac12 \lvert \xi \rvert^2$ và $p = 2$. Tìm $(I_\varphi)^*$ trên $L^2$, và so sánh nó với bảng của @sec:lcvf-conjugate. (b) Cho $m = 1$, $p = 1$ và $\varphi_0(\xi) = \lvert \xi \rvert$. Tìm $(I_\varphi)^*$ trên $L^\infty$, và so sánh nó với hàng thứ hai của bảng.
:::
