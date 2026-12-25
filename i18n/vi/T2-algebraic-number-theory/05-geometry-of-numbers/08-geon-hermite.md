---
title: "Định lý Hermite"
source: content/T2-algebraic-number-theory/05-geometry-of-numbers/08-geon-hermite.md
source_hash: "9a1921b6"
translator: agent
reviewed_by: ""
---

Có bao nhiêu trường số có một biệt thức cho trước? Theo @eq:nrmd-quadratic, có nhiều nhất một trường bậc hai. Ba trường bậc ba $\mathbb{Q}(\theta)$, $\mathbb{Q}(\zeta_3\theta)$ và $\mathbb{Q}(\zeta_3^2\theta)$ với $\theta = \sqrt[3]2$ là các trường con khác nhau của $\mathbb{C}$, và tất cả đều có biệt thức $-108$. Nhưng số trường luôn hữu hạn, ngay cả khi bậc không được cho. Đây là **định lý Hermite về biệt thức**.

## Hữu hạn trường

::: theorem thm:geon-hermite (Định lý Hermite)
Cho $X > 0$. Chỉ có hữu hạn trường số $K \subset \mathbb{C}$ với $\lvert d_K \rvert \leq X$.
:::

::: lean thm:geon-hermite
:::

Ý tưởng là tìm một số nguyên $\alpha$ sinh ra $K$ và có các liên hợp bị chặn. Chỉ có hữu hạn số nguyên như vậy. Một phần tử sinh phải khác các liên hợp của nó, và ta ép điều này bằng một vật dài theo một hướng và mảnh theo mọi hướng khác.

::: proof
Theo @eq:geon-lower, một trường bậc $n$ với $\lvert d_K \rvert \leq X$ có $\pi^n \leq 4X$. Vậy $n$ có hữu hạn giá trị. Trường $\mathbb{Q}$ là một trường, nên cho $n \geq 2$, và cố định ký số $(r_1, r_2)$. Ta dựng $\alpha \in \mathcal{O}_K$ sao cho $K = \mathbb{Q}(\alpha)$ và mọi liên hợp của $\alpha$ có giá trị tuyệt đối nhiều nhất là $R$, trong đó $R$ chỉ phụ thuộc vào $r_1$, $r_2$ và $X$.

*Trường hợp thứ nhất, $r_1 \geq 1$.* Áp dụng @prop:geon-box cho $\mathfrak{a} = \mathcal{O}_K$ với $c_i = \frac12$ với $i \geq 2$ và $c_1 = 2^{n-1}(\frac2\pi)^{r_2}\sqrt X$. Tích trong mệnh đề là $c_1 \cdot 2^{-(n-1)} = (\frac2\pi)^{r_2}\sqrt X$, nên điều kiện được thỏa mãn. Ta được $\alpha \neq 0$ trong $\mathcal{O}_K$ với $\lvert\sigma_1(\alpha)\rvert \leq c_1$ và $\lvert\sigma(\alpha)\rvert \leq \frac12$ với mọi phép nhúng $\sigma \neq \sigma_1$. Tích của mọi $\lvert\sigma(\alpha)\rvert$ là $\lvert\operatorname{N}(\alpha)\rvert \geq 1$. Vậy $\lvert\sigma_1(\alpha)\rvert > 1$, và $\sigma_1(\alpha)$ khác mọi $\sigma(\alpha)$ khác.

*Trường hợp thứ hai, $r_1 = 0$.* Bây giờ $\sigma_1$ là phức, và $\lvert\bar\sigma_1(\alpha)\rvert = \lvert\sigma_1(\alpha)\rvert$ với mọi $\alpha$. Vậy một cận cho các giá trị tuyệt đối không thể tách hai số. Thay vào đó ta lấy một hình chữ nhật mảnh trong tọa độ thứ nhất. Với $c > 0$, cho $C$ là tập các điểm $(z_1, \dots, z_{r_2})$ với
$$ \lvert\operatorname{Re}z_1\rvert \leq \tfrac12, \qquad \lvert\operatorname{Im}z_1\rvert \leq c, \qquad \lvert z_k \rvert \leq \tfrac12 \quad (k = 2, \dots, r_2) . $$
Nó compact, lồi và đối xứng, với thể tích $2c(\frac\pi4)^{r_2-1}$. Chọn $c$ sao cho thể tích này là $2^{n-r_2}\sqrt X$. Số đó ít nhất là $2^n\operatorname{covol}(j_K(\mathcal{O}_K))$ theo @thm:geon-covolume, nên theo @cor:geon-compact có $\alpha \neq 0$ trong $\mathcal{O}_K$ với $j_K(\alpha) \in C$. Như trước, chuẩn cho thấy $\lvert\sigma_1(\alpha)\rvert \geq 1$. Với $\sigma \neq \sigma_1, \bar\sigma_1$ ta có $\lvert\sigma(\alpha)\rvert \leq \frac12$, nên $\sigma_1(\alpha)$ khác các $\sigma(\alpha)$ này. Phần thực của nó có giá trị tuyệt đối nhiều nhất là $\frac12$, nên phần ảo của nó khác $0$. Vậy cũng có $\sigma_1(\alpha) \neq \bar\sigma_1(\alpha)$.

Trong cả hai trường hợp, số $\sigma_1(\alpha)$ chỉ xuất hiện một lần trong các số $\sigma(\alpha)$. Theo @eq:nfld-char-poly, mỗi liên hợp của $\alpha$ xuất hiện $n/d$ lần trong đó, với $d$ là bậc của $\alpha$. Vậy $d = n$ và $K = \mathbb{Q}(\alpha)$.

Theo @thm:nfld-bounded, chỉ có hữu hạn số nguyên đại số có bậc nhiều nhất là $n$ mà các liên hợp có giá trị tuyệt đối nhiều nhất là $R$. Mỗi số đó sinh ra một trường. Vậy có hữu hạn trường $K$ với mỗi giá trị trong hữu hạn giá trị của $n$ và $(r_1, r_2)$.
:::

Chứng minh này cũng là một phương pháp. Nó liệt kê hữu hạn đa thức chứa một phần tử sinh của mọi trường với $\lvert d_K \rvert \leq X$. Các danh sách rất dài, và các bảng trường số được lập bằng những cận tốt hơn.

::: example ex:geon-hermite-quadratic (Các trường bậc hai trong chứng minh của Hermite)
Cho $n = 2$ và $X = 8$. Trong trường hợp thứ nhất $c_1 = 2\sqrt8 = 5.65\ldots$, nên $\alpha$ là một nghiệm của $x^2 + bx + c$ với một nghiệm trong $[-\frac12, \frac12]$ và nghiệm kia trong $[-c_1, c_1]$. Các trường bậc hai thực với $d_K \leq 8$ là $\mathbb{Q}(\sqrt5)$ và $\mathbb{Q}(\sqrt2)$. Với $\sqrt2 - 1$ và liên hợp $-\sqrt2 - 1$ của nó, đa thức là $x^2 + 2x - 1$. Với $\mathbb{Q}(\sqrt5)$, số nguyên $\sqrt5 - 2$ ứng với $x^2 + 4x - 1$ thỏa mãn các cận.
:::

## Các biệt thức nhỏ nhất

Cận dưới @eq:geon-lower tốt đến đâu? Bảng tiếp theo so sánh nó với sự thật cho các bậc $2$, $3$ và $4$. Các giá trị nhỏ nhất được phát biểu mà không chứng minh. Chúng nằm trong [@odlyzko1990, Table 1], cùng với các giá trị cho những bậc lớn hơn.

| $(r_1, r_2)$ | cận dưới của $\lvert d_K \rvert$ | $\lvert d_K \rvert$ nhỏ nhất | $d_K$ | một đa thức |
| --- | --- | --- | --- | --- |
| $(2, 0)$ | $4$ | $5$ | $5$ | $x^2 - x - 1$ |
| $(0, 1)$ | $2.47$ | $3$ | $-3$ | $x^2 + x + 1$ |
| $(3, 0)$ | $20.25$ | $49$ | $49$ | $x^3 + x^2 - 2x - 1$ |
| $(1, 1)$ | $12.49$ | $23$ | $-23$ | $x^3 - x - 1$ |
| $(4, 0)$ | $113.78$ | $725$ | $725$ | $x^4 - x^3 - 3x^2 + x + 1$ |
| $(2, 1)$ | $70.18$ | $275$ | $-275$ | $x^4 - x^3 + 2x - 1$ |
| $(0, 2)$ | $43.29$ | $117$ | $117$ | $x^4 - x^3 - x^2 + x + 1$ |

Hai cột cuối có thể được kiểm tra bằng chính cận này. Số $d_K$ là biệt thức của đa thức chia cho một bình phương $m^2$ (@thm:nrmd-index). Đa thức trong hàng $(2, 1)$ bất khả quy và có biệt thức $-275 = -5^2 \cdot 11$. Nếu $m$ bằng $5$ thì $\lvert d_K \rvert$ sẽ bằng $11$, và số này nhỏ hơn $70.18$. Vậy $m = 1$. Các hàng khác tương tự.

Các giá trị thật tăng nhanh hơn cận của chúng ta nhiều (@fig:geon-discriminants). Các phương pháp giải tích với hàm zeta của $K$, mà Chương 10 giới thiệu, cho những cận tốt hơn với các bậc lớn [@odlyzko1990].

::: figure fig:geon-discriminants {fig=t2-geon-discriminants width=0.88}
Cận dưới của @eq:geon-lower (các điểm rỗng) và $\lvert d_K \rvert$ nhỏ nhất (các điểm đặc) cho mỗi ký số có bậc $2$, $3$ và $4$, trên thang lôgarit. Số các phép nhúng thực tăng từ trái sang phải trong mỗi bậc.
:::

::: check chk:geon-hermite
1. Với những bậc $n$ nào thì một trường với $\lvert d_K \rvert \leq 100$ có thể tồn tại, theo cận $\pi^n/4$?
2. Trong trường hợp thứ nhất của chứng minh, vì sao biết $\alpha \notin \mathbb{Q}$ là chưa đủ?
3. Trường hợp thứ nhất hỏng ở đâu khi $r_1 = 0$? Cho một $\alpha$ trong $\mathbb{Q}(\zeta_5)$ với $\lvert\sigma_1(\alpha)\rvert > 1$ và $\lvert\sigma_2(\alpha)\rvert < 1$ không sinh ra trường này.
:::
