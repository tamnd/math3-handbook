---
title: "Các quy tắc và ví dụ"
source: content/N16-ergodic-theory/08-entropy/05-kse-rules.md
source_hash: "b3699abc"
translator: agent
reviewed_by: ""
---

Khi ta lấy lũy thừa, nghịch đảo, tích và mở rộng, entropy được suy ra theo các quy tắc.

::: proposition prop:kse-rules (Các quy tắc cho entropy của hệ)
1. Ta có $h_\mu(T^k) = k \, h_\mu(T)$ với $k \ge 1$.
2. Nếu $T$ khả nghịch, thì $h_\mu(T^{-1}) = h_\mu(T)$.
3. Ta có $h_{\mu \times \nu}(T \times S) = h_\mu(T) + h_\nu(S)$.
4. [[natural-extension|Mở rộng tự nhiên]] của một hệ chuẩn có cùng entropy với hệ đó.
:::

::: proof
*Phần 1.* Cho $\xi$ là một phân hoạch hữu hạn, và đặt $\zeta = \xi_0^{k-1}$. Phân hoạch mịn chung của các $T^{-kj}\zeta$ với $j < n$ là $\xi_0^{kn-1}$, nên $h_\mu(T^k, \zeta) = \lim_n \frac1n H(\xi_0^{kn-1}) = k \, h_\mu(T, \xi)$. Do đó $h_\mu(T^k) \ge k \, h_\mu(T)$. Vì $\zeta$ làm mịn $\xi$, ta cũng có $h_\mu(T^k, \xi) \le h_\mu(T^k, \zeta) = k \, h_\mu(T, \xi)$. Điều này cho bất đẳng thức còn lại.

*Phần 2.* Phân hoạch mịn chung của $\xi, T\xi, \dots, T^{n-1}\xi$ là $T^{n-1}(\xi_0^{n-1})$, và $T^{n-1}$ bảo toàn độ đo.

*Phần 3.* Với các phân hoạch hữu hạn $\xi$ của $X$ và $\eta$ của $Y$, gọi $\xi \times \eta$ là phân hoạch thành các tập $A \times B$. Phân hoạch mịn chung của $n$ bước là $\xi_0^{n-1} \times \eta_0^{n-1}$. Nó là phân hoạch mịn chung của hai phân hoạch độc lập có các entropy $H(\xi_0^{n-1})$ và $H(\eta_0^{n-1})$. Vậy
$$ h(T \times S, \xi \times \eta) = h_\mu(T, \xi) + h_\nu(S, \eta) , $$ {#eq:kse-product}
và cận trên đúng lấy trên các phân hoạch này là $h_\mu(T) + h_\nu(S)$, dù hữu hạn hay vô hạn. Ta chứng minh rằng các phân hoạch này là đủ. Cho $\zeta$ là một phân hoạch hữu hạn của $X \times Y$. Một tập của một σ-đại số được sinh ra thuộc σ-đại số sinh bởi đếm được tập trong số các tập sinh, vì các tập có tính chất này tạo thành một σ-đại số. Vậy có các hình chữ nhật $A_i \times B_i$, $i = 1, 2, \dots$, sao cho các ô của $\zeta$ thuộc σ-đại số mà các hình chữ nhật đó sinh ra. Gọi $\xi_n$ là phân hoạch hữu hạn mà $A_1, \dots, A_n$ sinh ra, và gọi $\eta_n$ là phân hoạch mà $B_1, \dots, B_n$ sinh ra. Theo @thm:kse-entropy-rules ta có $H(\zeta \mid \xi_n \times \eta_n) \to 0$. Phần 3 của @prop:kse-rate cho $h(T \times S, \zeta) \le h_\mu(T) + h_\nu(S)$.

*Phần 4.* Cho $\varphi : \widehat{X} \to X$ là ánh xạ nhân tử. Theo @prop:kse-invariant entropy của $\widehat{T}$ không nhỏ hơn entropy của $T$. Các tập Borel của một không gian chuẩn được sinh ra bởi đếm được tập. Vậy có các phân hoạch hữu hạn $\eta_1, \eta_2, \dots$ của $X$ sinh ra $\mathcal{B}$ sao cho $\eta_{n+1}$ làm mịn $\eta_n$. Gọi $\zeta_n$ là phân hoạch mịn chung của các $\widehat{T}^j \varphi^{-1} \eta_n$ với $0 \le j \le n$. Khi đó $\zeta_{n+1}$ làm mịn $\zeta_n$, và theo phần 3 của @thm:mps-natural-extension các phân hoạch này sinh ra các tập Borel của $\widehat{X}$. Vì $\zeta_n = \widehat{T}^n \varphi^{-1}\big( (\eta_n)_0^n \big)$, ta có
$$ h(\widehat{T}, \zeta_n) = h\big( \widehat{T}, \varphi^{-1} ((\eta_n)_0^n) \big) = h_\mu\big( T, (\eta_n)_0^n \big) = h_\mu(T, \eta_n) \le h_\mu(T) . $$
Theo phần 3 của @thm:kse-kolmogorov-sinai vế trái dần tới $h(\widehat{T})$.
:::

Theo phần 3, tích với một phép quay có cùng entropy. Vậy entropy không cho thấy một phép quay ở bên trong một hệ.

## Các tự đẳng cấu của xuyến

Không dễ tìm một phân hoạch sinh tốt cho ánh xạ con mèo. Chứng minh sau đây không cần đến nó. Chứng minh này đo xem một hộp nhỏ bị kéo giãn ra sao.

::: proposition prop:kse-cat (Các tự đẳng cấu hypebolic của xuyến hai chiều)
Cho $A$ là một ma trận nguyên $2 \times 2$ với $\det A = \pm 1$ và không có trị riêng nào có giá trị tuyệt đối $1$. Gọi $\lambda$ là trị riêng của nó với $\lvert \lambda \rvert > 1$. Khi đó tự đẳng cấu $T_A$ của $\mathbb{T}^2$ có entropy $h_m(T_A) = \log \lvert \lambda \rvert$.
:::

::: proof
Các trị riêng $\lambda$ và $\pm \lambda^{-1}$ là thực, vì hai trị riêng phức liên hợp có tích $\pm 1$ thì có giá trị tuyệt đối $1$. Gọi $u, s$ là các vectơ riêng đơn vị ứng với chúng. Viết $v = au + bs$ và $\lVert v \rVert = \max(\lvert a \rvert, \lvert b \rvert)$. Khi đó $A$ nhân $\lvert a \rvert$ với $\lvert \lambda \rvert$ và nhân $\lvert b \rvert$ với $\lvert \lambda \rvert^{-1}$. Ta viết $L = \lvert \lambda \rvert$. Với $N = 2^i$, gọi $\xi_N$ là phân hoạch của $\mathbb{T}^2$ thành $N^2$ hình vuông. Trong dãy phân hoạch này, phân hoạch sau làm mịn phân hoạch trước, và chúng sinh ra các tập Borel.

*Cận dưới.* Chọn $\delta > 0$ đủ nhỏ để $0$ là vectơ nguyên duy nhất với $\lVert v \rVert \le (L + 1) \delta$. Chọn $N$ đủ lớn để hai điểm của cùng một hình vuông khác nhau một vectơ với $\lVert v \rVert \le \delta$. Cho $x$ và $y$ thuộc cùng một ô của $\xi_0^{n-1}$, với $\xi = \xi_N$. Với $0 \le j < n$ gọi $v_j$ là một vectơ với $\lVert v_j \rVert \le \delta$ và $T_A^j y = T_A^j x + v_j$ trên xuyến. Vectơ $A v_j - v_{j+1}$ là một vectơ nguyên, và $\lVert A v_j - v_{j+1} \rVert \le (L + 1) \delta$. Vậy $v_{j+1} = A v_j$, và $v_{n-1} = A^{n-1} v_0$. Tọa độ thứ nhất $a$ của $v_0$ thỏa mãn $L^{n-1} \lvert a \rvert \le \delta$. Vậy $y - x$ nằm trong một hình bình hành có các cạnh $2 \delta L^{-(n-1)}$ và $2 \delta$, và
$$ m\big( \xi_0^{n-1}(x) \big) \le 4 \delta^2 L^{-(n-1)} \qquad \text{với mỗi } x . $$ {#eq:kse-cat-cell}
Lấy $-\log$ và tính tích phân, ta được $H(\xi_0^{n-1}) \ge (n - 1) \log L - \log(4 \delta^2)$. Do đó $h_m(T_A) \ge \log L$.

*Cận trên.* Cố định $N \ge 2$ và $\xi = \xi_N$. Chọn $\delta > 0$ sao cho mỗi tập điểm của xuyến mà các hiệu của chúng có $\lVert v \rVert \le \delta$ gặp không quá $4$ hình vuông của $\xi_N$. Với $n \ge 1$, phủ hình vuông đơn vị $[0, 1)^2$ bằng một lưới các hình bình hành có cạnh $\delta L^{-n}$ theo hướng $u$ và cạnh $\delta$ theo hướng $s$. Ta cần không quá $C L^n$ hình như vậy, với $C$ không phụ thuộc $n$. Chúng cắt hình vuông đơn vị thành các ô của một phân hoạch $\zeta_n$ của $\mathbb{T}^2$. Với $0 \le j < n$, ảnh của một ô của $\zeta_n$ qua $T_A^j$ nằm trong một hình bình hành có các cạnh $\delta L^{j-n}$ và $\delta L^{-j}$. Cả hai không quá $\delta$. Vậy ảnh này gặp không quá $4$ hình vuông, và một ô của $\zeta_n$ gặp không quá $4$ ô của $T_A^{-j}\xi$. Điều này cho
$$ H(\xi_0^{n-1}) \le H(\zeta_n) + \sum_{j=0}^{n-1} H(T_A^{-j}\xi \mid \zeta_n) \le \log C + n \log L + n \log 4 . $$ {#eq:kse-cat-upper}
Vậy $h_m(T_A, \xi_N) \le \log L + \log 4$ với mỗi $N$, và $h_m(T_A) \le \log L + \log 4$ theo phần 3 của @thm:kse-kolmogorov-sinai.

Hằng số $\log 4$ biến mất nhờ các lũy thừa. Ma trận $A^k$ thỏa mãn các giả thiết với trị riêng $\lambda^k$. Vậy $k \, h_m(T_A) = h_m(T_A^k) \le k \log L + \log 4$. Chia cho $k$ và cho $k \to \infty$.
:::

::: example ex:kse-cat (Ánh xạ con mèo)
Ma trận với các hàng $(2, 1)$ và $(1, 1)$ có $\lambda = \frac{3 + \sqrt 5}{2}$. Vậy entropy của ánh xạ con mèo là $\log \frac{3 + \sqrt 5}{2} = 0.9624$. Ma trận với các hàng $(3, 1)$ và $(2, 1)$ có vết $4$ và $\lambda = 2 + \sqrt 3$, nên entropy của nó là $1.3170$. Cả hai tự đẳng cấu có phổ Lebesgue đếm được (@thm:kpm-lebesgue), và chúng không đẳng cấu với nhau.
:::

## Ánh xạ cảm sinh

Với một tập $A$ có độ đo dương, $T_A$ là [[induced-transformation|phép biến đổi cảm sinh]]: lần quay lại đầu tiên vào $A$, với độ đo $\mu_A = \mu(\cdot \cap A) / \mu(A)$. Theo định lý Kac, một bước của $T_A$ trung bình mất $1/\mu(A)$ bước của $T$. Vậy nó phải mang lượng thông tin gấp $1/\mu(A)$ lần. Với một hệ ergodic khả nghịch, điều này đúng:
$$ h_{\mu_A}(T_A) = \frac{h_\mu(T)}{\mu(A)} . $$ {#eq:kse-abramov}
Đây là công thức Abramov [@abramov1959]. @exr:kse-abramov chứng minh nó cho các không gian chuẩn.

::: check chk:kse-rules
1. Tính entropy của bình phương của ánh xạ con mèo, của ánh xạ ngược của nó, và của tích của nó với một phép quay.
2. Ma trận với các hàng $(1, 1)$ và $(1, 0)$ có định thức $-1$. Entropy của tự đẳng cấu của nó là bao nhiêu? Tự đẳng cấu này liên hệ thế nào với ánh xạ con mèo?
3. Vì sao chứng minh cận dưới trong @prop:kse-cat không dùng được cho một ma trận có các trị riêng $1$ và $1$?
:::
