---
title: "Các họ mặt cầu"
source: content/G16-symplectic-geometry/09-holomorphic-curves/08-jhol-moduli.md
source_hash: "5f8df6f0"
translator: agent
reviewed_by: ""
---

Trong @sec:jhol-spheres, cấu trúc $J$ là đặc biệt, và ta đã có thể viết ra mọi mặt cầu thuộc lớp $A$. Các ứng dụng cần một mặt cầu qua một điểm cho trước với một $J$ mà ta không được chọn tự do. Ta không thể viết nó ra. Ta chỉ có thể đi theo các mặt cầu đã biết dọc theo một đường các cấu trúc. Mục này giải thích cách làm. Định lý chính của nó được phát biểu, và các bước dưới đây là một kế hoạch của chứng minh chứ không phải là một chứng minh.

## Có thể kỳ vọng bao nhiêu mặt cầu

Cho $(M, \omega)$ có số chiều $2n$, cho $J$ tương thích, và cho $A$ là một lớp các mặt cầu. Không gian các ánh xạ $J$-chỉnh hình $u \colon S^2 \to M$ thuộc lớp $A$ có *số chiều kỳ vọng*
$$ 2n + 2c_1(A) . $$ {#eq:jhol-dimension}
Ở đây $c_1(A)$ là số $c_1(u)$ của @def:jhol-chern-number. Công thức *được phát biểu*. Nó là chỉ số của một toán tử tuyến tính, đạo hàm của phương trình $u_t = J(u)u_s$ [@wendl2010, Definition 4.2]. Với một $J$ điển hình (generic), không gian các ánh xạ không phân tích được qua một ánh xạ có bậc ít nhất là $2$ là một đa tạp có số chiều này.

Ta có thể thử công thức với các đường thẳng trong $\mathbb{C}P^n$. Các ánh xạ $[\zeta a + b]$ với $a, b \in \mathbb{C}^{n + 1}$ độc lập phụ thuộc vào $2n + 2$ số phức, sai khác một nhân tử chung. Điều này cho $2(2n + 2) - 2 = 4n + 2$ tham số thực. Và $2n + 2(n + 1)$ là cùng một số.

Nhóm các ánh xạ Möbius có số chiều thực $6$, và nó tác động lên các tham số hóa. Vậy số chiều kỳ vọng của không gian các mặt cầu không kể tham số hóa là $2n + 2c_1(A) - 6$. Nếu ta đánh dấu một điểm trên mỗi mặt cầu, ta thêm $2$. Ta viết $\mathcal{M}(A, J)$ cho không gian các cặp $(u, \zeta)$ với $\zeta \in S^2$, trong đó $(u, \zeta)$ và $(u \circ \varphi, \varphi^{-1}(\zeta))$ được coi là một. *Ánh xạ lấy giá trị* của nó là $\operatorname{ev}(u, \zeta) = u(\zeta) \in M$.

Với $M = S^2 \times T$ và $A = [S^2 \times \{c\}]$, ta có $c_1(A) = 2$. Vậy số chiều kỳ vọng của $\mathcal{M}(A, J)$ là $2n + 4 - 6 + 2 = 2n$, bằng số chiều của $M$. Ta kỳ vọng có hữu hạn mặt cầu đi qua một điểm. Với $J = j \oplus J_T$, ánh xạ $\operatorname{ev}$ là một song ánh, theo @prop:jhol-product-spheres.

## Một mặt cầu qua mỗi điểm

::: theorem thm:jhol-spheres-exist (Các mặt cầu trong tích, được phát biểu) {lean="none: Mathlib has no holomorphic curves in almost complex manifolds"}
Cho $n \ge 2$ và $L > 0$, và cho $T = \mathbb{R}^{2n - 2}/L\mathbb{Z}^{2n - 2}$ với dạng $\omega_T$ do $\omega_0$ cảm sinh. Cho $\sigma$ là một dạng diện tích dương trên $S^2$ có diện tích $a$. Cho $J$ là một cấu trúc hầu phức bất kỳ trên $M = S^2 \times T$ tương thích với $\sigma \oplus \omega_T$. Khi đó qua mỗi điểm của $M$ có một mặt cầu $J$-chỉnh hình thuộc lớp $A = [S^2 \times \{c\}]$. Năng lượng của nó là $a$.
:::

Định lý này bắt nguồn từ Gromov [@gromov1985]. Các bài giảng [@wendl2010, Section 5.1] thực hiện chứng minh với $J$ điển hình và với nhiều đa tạp khác ngoài xuyến. Kế hoạch có năm bước.

1. *Điểm xuất phát.* Với $J_0 = j \oplus J_T$, các mặt cầu là các thớ, và có đúng một mặt cầu qua mỗi điểm. Ta đã chứng minh điều này.
2. *Các cấu trúc chính quy.* Với phần lớn các $J$, không gian $\mathcal{M}(A, J)$ là một đa tạp có số chiều $2n$. Cấu trúc $J_0$ là một trong các cấu trúc chính quy. Theo @thm:jhol-compatible, có một đường $J_t$ từ $J_0$ đến một $J_1$ chính quy. Với phần lớn các đường, hợp của các không gian $\mathcal{M}(A, J_t)$ theo $t$ là một đa tạp có số chiều $2n + 1$. Biên của nó gồm $\mathcal{M}(A, J_0)$ và $\mathcal{M}(A, J_1)$. Bước này được phát biểu.
3. *Tính compact.* Lớp $A$ có diện tích symplectic dương nhỏ nhất, như ta chỉ ra dưới đây. Vậy @cor:jhol-no-bubble nói rằng hợp trong bước 2 là compact. Điều này dựa trên định lý của Gromov.
4. *Phép đếm.* Ánh xạ lấy giá trị trên hợp là một phép đồng luân giữa hai ánh xạ lấy giá trị, theo một nghĩa rộng: miền xác định của nó có thể thay đổi hình dạng theo $t$. Số các nghịch ảnh của một giá trị chính quy, theo modulo $2$, là như nhau ở hai đầu. Với $J_0$, số này là $1$. Vậy với $J_1$ nó lẻ, và không điểm nào của $M$ bị bỏ sót.
5. *Mọi cấu trúc.* Cho $J$ là tùy ý và $x \in M$. Có các cấu trúc chính quy $J_k \to J$, và các $J_k$-mặt cầu $u_k$ thuộc lớp $A$ với $u_k(\zeta_k) = x$. Theo @cor:jhol-no-bubble, ta có thể giả sử rằng chúng hội tụ trên $S^2$ tới một $J$-mặt cầu $u$, và rằng $\zeta_k \to \zeta$. Khi đó $u(\zeta) = x$.

@fig:jhol-moduli cho thấy bước 4. Nếu một mặt cầu có thể biến mất mà không đi thành cặp với một mặt cầu khác thì số đếm sẽ thay đổi. Theo tính compact trong bước 3, điều này không thể xảy ra.

::: figure fig:jhol-moduli {fig=g16-jhol-moduli width=0.75}
Các mặt cầu qua một điểm $x$ với một đường các cấu trúc $J_t$, được vẽ như các điểm trên $t$. Lúc đầu có một mặt cầu. Các mặt cầu mới xuất hiện theo cặp, và chúng biến mất theo cặp, nên số mặt cầu trên một $t$ điển hình là lẻ: ở đây nó là $1$, rồi $3$, rồi $1$.
:::

Diện tích nhỏ nhất là một sự kiện mà ta có thể chứng minh ngay bây giờ.

::: lemma lem:jhol-least-area (Diện tích nhỏ nhất trong tích) {lean="none: Mathlib has no integration of forms on surfaces"}
Cho $v = (\varphi, w) \colon S^2 \to S^2 \times T$ là một mặt cầu trơn. Khi đó *diện tích symplectic* của nó, tức là tích phân $\int v^*(\sigma \oplus \omega_T)$, bằng $a\deg\varphi$. Vậy không mặt cầu trơn nào trong $S^2 \times T$ có diện tích symplectic nằm thực sự giữa $0$ và $a$.
:::

::: proof
Diện tích symplectic là $\int\varphi^*\sigma + \int w^*\omega_T$, và số hạng thứ nhất là $a\deg\varphi$. Vì $S^2$ đơn liên, $w$ nâng được thành một ánh xạ trơn $\tilde w \colon S^2 \to \mathbb{R}^{2n - 2}$ (@thm:covr-lifting-criterion). Ở đó $\omega_T$ trở thành $\omega_0$, một dạng khớp. Vậy số hạng thứ hai bằng $0$ theo định lý Stokes.
:::

Ở đây việc $T$ là xuyến có vai trò quan trọng. Trong $S^2 \times N$ với một đa tạp đóng $N$ chứa các mặt cầu có diện tích nhỏ, một mặt cầu thuộc lớp $A$ có thể tách thành một bong bóng trong $N$ và một phần còn lại. Khi đó bước 3 không còn đúng, và cần các công cụ khác.

Trong Chương 10, định lý này được kết hợp với @thm:jhol-monotonicity. Ở đó một hình cầu bán kính $r$ nằm trong $S^2 \times T$, và trên nó $J$ là ảnh của cấu trúc phức chuẩn của $\mathbb{C}^n$. Định lý cho một mặt cầu có diện tích $a$ đi qua tâm của hình cầu. Theo tính đơn điệu, phần nằm trong hình cầu có diện tích ít nhất là $\pi r^2$. Vậy $\pi r^2 \le a$.

::: check chk:jhol-moduli
1. Tìm số chiều kỳ vọng của không gian các đường cônic được tham số hóa trong $\mathbb{C}P^2$, và so sánh nó với một phép đếm trực tiếp các hệ số.
2. Số chiều của không gian các đường thẳng qua một điểm cố định của $\mathbb{C}P^n$ là bao nhiêu?
3. Vì sao phép đếm trong bước 4 là một phát biểu về tính chẵn lẻ chứ không phải về chính số đó?
:::
