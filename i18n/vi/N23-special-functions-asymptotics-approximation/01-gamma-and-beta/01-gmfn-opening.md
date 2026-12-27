---
title: "Một hàm nữa có quy tắc f(x + 1) = x f(x)"
source: content/N23-special-functions-asymptotics-approximation/01-gamma-and-beta/01-gmfn-opening.md
source_hash: "6f48b857"
translator: agent
reviewed_by: ""
---

Đặt $G(x) = \Gamma(x) \, (1 + 0.1 \sin 2\pi x)$ với $x > 0$. Đây là hàm nét đứt của @fig:gmfn-impostor. Thừa số $p(x) = 1 + 0.1 \sin 2\pi x$ có chu kỳ 1, và $p(1) = 1$. Vậy
$$ G(1) = 1 , \qquad G(x + 1) = x \Gamma(x) \, p(x) = x G(x) \quad \text{với mọi } x > 0 . $$ {#eq:gmfn-impostor}
Từ đó suy ra $G(n + 1) = n!$ với mỗi số nguyên $n \ge 0$. Hàm $G$ dương, có đạo hàm mọi cấp, và không phải là $\Gamma$: tại $x = \frac14$ thừa số bằng $1.1$.

Chỉ quy tắc và giá trị tại 1 thì chưa đủ để xác định một hàm trên $(0, \infty)$. Thật ra ta vẫn còn rất nhiều cách chọn hàm.

::: example ex:gmfn-all-solutions (Mọi nghiệm của quy tắc)
Cho $f$ là một hàm bất kỳ trên $(0, \infty)$ với $f(x + 1) = x f(x)$. Đặt $p = f / \Gamma$. Khi đó $p(x + 1) = \frac{x f(x)}{x \Gamma(x)} = p(x)$, nên $p$ có chu kỳ 1. Ngược lại, nếu $p$ có chu kỳ 1, thì $f = p \Gamma$ thỏa mãn quy tắc. Vậy tập nghiệm gồm đúng các hàm $p \Gamma$, trong đó $p$ là hàm có chu kỳ 1. Ta có thể chọn các giá trị của $f$ trên $(0, 1]$ tùy ý, và quy tắc cho tất cả các giá trị còn lại.
:::

Vậy ta cần thêm một tính chất nữa, và tính chất ấy phải dễ kiểm tra đối với các hàm gặp trong thực tế. Thừa số $p$ phải là hằng số. Chương này đưa ra hai tính chất buộc $p$ phải như vậy.

- *Một tính chất trên trục thực.* Thừa số $p$ lặp lại các sóng của nó với cùng độ cao trong mỗi khoảng $[n, n + 1]$. Hàm $\ln f = \ln \Gamma + \ln p$ cũng có các sóng này. Đồ thị của $\ln \Gamma$ trở nên gần như thẳng trên một khoảng có độ dài 1 khi $x$ lớn. Vậy ở đó các sóng của $\ln p$ phải lộ ra thành những chỗ mà đồ thị cong xuống phía dưới. Nếu $\ln f$ lồi thì không có những chỗ như vậy, và $p$ là hằng số.
- *Một tính chất trong mặt phẳng phức.* Một hàm chỉnh hình $p$ có chu kỳ 1 và không phải là hằng số thì tăng nhanh theo ít nhất một trong hai hướng $\operatorname{Im} z \to \pm\infty$. Chẳng hạn, $|\sin 2\pi(x + iy)|$ tăng như $\frac12 e^{2\pi |y|}$. Hàm $|\Gamma(x + iy)|$ tiến tới 0 như $e^{-\pi |y|/2}$ nhân với một lũy thừa của $|y|$, và như thế không đủ để giữ cho tích khỏi lớn lên. Nếu $f$ bị chặn trong dải $1 \le \operatorname{Re} z < 2$, thì $p$ là hằng số.

Ý tưởng thứ nhất dẫn đến định lý Bohr-Mollerup, và ý tưởng thứ hai dẫn đến định lý Wielandt. @sec:gmfn-bohr-mollerup chứng minh cả hai định lý. Các chứng minh không dùng các hình ở trên, nhưng đi theo các hình ấy.

::: check chk:gmfn-opening
1. Kiểm tra @eq:gmfn-impostor tại $x = \frac14$: tính $G(\frac14) / \Gamma(\frac14)$ và $G(\frac54) / \Gamma(\frac54)$.
2. Tìm một hàm liên tục $f$ trên $(0, \infty)$ sao cho $f(1) = 1$, $f(x + 1) = x f(x)$ với mọi $x > 0$, và $f(\frac12) = 0$.
3. Giả sử $f(x + 1) = x f(x)$ với mọi $x > 0$, và giả sử $f / \Gamma$ có giới hạn khi $x \to \infty$. Chỉ ra rằng $f = c \, \Gamma$ với một hằng số $c$.
:::
