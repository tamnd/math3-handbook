---
title: "Trở lại các tích phân kỳ dị"
source: content/N13-harmonic-analysis/08-hardy-spaces/03-hhs-singular.md
source_hash: "d94efff1"
translator: agent
reviewed_by: ""
---

Một toán tử Calderón-Zygmund chỉ ánh xạ $L^1$ vào $L^1$ yếu. Trên $H^1$ ta có cận mạnh.

::: theorem thm:hhs-singular (Từ $H^1$ vào $L^1$) {lean="none: new; Mathlib has no singular integrals and no Hardy spaces"}
Cho $T$ là một toán tử tuyến tính trên $L^2(\mathbb{R}^n)$ với $\lVert Tf \rVert_2 \le A \lVert f \rVert_2$, và có một nhân $K$ ngoài đường chéo thỏa mãn điều kiện Hörmander với cùng hằng số $A$. Với $f \in H^1(\mathbb{R}^n)$ cho $Tf$ là giá trị của mở rộng của $T$ lên $L^1(\mathbb{R}^n)$ (@thm:hcz-weak). Khi đó
$$ \lVert Tf \rVert_1 \le C_n \, A \, \lVert f \rVert_{H^1} , \qquad C_n = 1 + (2 \sqrt n)^{n/2} . $$ {#eq:hhs-singular}
:::

Theo @eq:hcz-kernel-hormander, định lý đúng với mỗi toán tử Calderón-Zygmund, nói riêng là với $H$ và với các phép biến đổi Riesz $R_j$. Với một nguyên tử, ta dùng cận trong $L^2$ ở gần hình lập phương của nó, và dùng $\int a = 0$ ở xa hình lập phương đó. Bước thứ hai đi từ các nguyên tử tới các tổng.

::: proof
*Các nguyên tử.* Cho $a$ là một nguyên tử trên hình lập phương đóng $Q$ có tâm $z$. Khi đó $\lVert a \rVert_2 \le |Q|^{-1/2}$. Theo bất đẳng thức Cauchy-Schwarz, $\int_{Q^*} |Ta| \, dx \le |Q^*|^{1/2} \, A \, \lVert a \rVert_2 \le (2 \sqrt n)^{n/2} A$.

Cho $x \notin Q^*$ và $y \in Q$. Khi đó $|x - z| > \sqrt n \, \ell(Q) \ge 2 |y - z|$. Với hầu hết mọi $x$ như vậy, @eq:hcz-off-diagonal cho $Ta(x) = \int_Q K(x, y) a(y) \, dy$. Vì $\int a = 0$, ta có thể trừ $K(x, z)$ khỏi $K(x, y)$. Vậy theo định lý Tonelli và @eq:hcz-hormander
$$ \int_{\mathbb{R}^n \setminus Q^*} |Ta| \, dx \le \int_Q |a(y)| \int_{|x - z| > 2|y - z|} |K(x, y) - K(x, z)| \, dx \, dy \le A \, \lVert a \rVert_1 \le A . $$
Gộp lại, $\lVert Ta \rVert_1 \le C_n A$ với mỗi nguyên tử.

*Các tổng.* Cho $f = \sum_j c_j a_j$ là một phân tích nguyên tử, và cho $f_m$ là tổng của $m$ số hạng đầu. Khi đó $f_m \to f$ trong $L^1$, nên $Tf_m \to Tf$ theo độ đo nhờ @lem:hcz-extension. Mặt khác $Tf_m = \sum_{j \le m} c_j Ta_j$, và tổng này hội tụ trong $L^1$ tới một hàm $g$ có $\lVert g \rVert_1 \le C_n A \sum_j |c_j|$. Giới hạn theo độ đo là duy nhất, nên $Tf = g$. Lấy cận dưới đúng trên mọi phân tích.
:::

## Vì sao một cận cho các nguyên tử là chưa đủ

Cho $T$ tuyến tính trên các tổ hợp tuyến tính hữu hạn của các nguyên tử, với $\lVert Ta \rVert_1 \le 1$ cho mọi nguyên tử $a$. Nếu $f = \sum_j c_j a_j$ là một tổng hữu hạn, thì $\lVert Tf \rVert_1 \le \sum_j |c_j|$. Nhưng $\lVert f \rVert_{H^1}$ là cận dưới đúng trên cả các tổng vô hạn, và cận dưới đúng trên các tổng hữu hạn có thể lớn hơn nhiều. Bownik đưa ra một ví dụ [@bownik2005]. Đó là một phiếm hàm tuyến tính trên một không gian con trù mật của $H^1$. Nó bị chặn trên mọi nguyên tử bởi cùng một hằng số, nhưng không có mở rộng bị chặn nào lên $H^1$. Vậy ta cần một kết quả thứ hai để có $T \big( \sum_j c_j a_j \big) = \sum_j c_j T a_j$ với các tổng vô hạn. Với các tích phân kỳ dị, kết quả này là cận yếu trong $L^1$. Cận trong $L^2$ là chưa đủ, vì $f_m$ không nhất thiết hội tụ trong $L^2$.

::: check chk:hhs-singular
1. Chứng minh dùng $\int a = 0$ ở đâu?
2. Áp dụng @thm:hhs-singular cho ánh xạ đồng nhất. Định lý nói gì?
3. Cho $f \in H^1(\mathbb{R})$. Vì sao $\int_{|x| > R} |Hf| \, dx$ nhỏ khi $R$ lớn, nhưng nói chung không có cỡ $\frac1R$?
:::
