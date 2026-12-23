---
title: "Nhìn xa hơn: đặc số p từ các số p-adic"
source: content/T5-local-fields/09-witt-vectors/09-lwit-view.md
source_hash: "81cf3842"
translator: agent
reviewed_by: ""
---

Phép dựng $W$ đưa ta từ đặc số $p$ đến đặc số $0$. Cũng có một con đường quay lại. Gọi $\mathcal{O}$ là vành định giá của $\mathbb{C}_p$ (@def:lext-complex), với $\lvert p \rvert = \frac1p$. Trường $\mathbb{C}_p$ là đóng đại số (@thm:lext-complex), nên mỗi phần tử của $\mathcal{O}$ có các căn bậc $p$ trong $\mathcal{O}$. Gọi $R$ là tập mọi dãy
$$ x = (x^{(0)}, x^{(1)}, x^{(2)}, \ldots) , \qquad x^{(m)} \in \mathcal{O} , \quad (x^{(m + 1)})^p = x^{(m)} . $$ {#eq:lwit-tilt}
Vậy $x$ là một phần tử $x^{(0)}$ cùng với một căn bậc $p$ đã chọn của nó, một căn bậc $p$ đã chọn của căn này, và cứ tiếp tục như vậy.

::: proposition prop:lwit-tilt (Một vành hoàn chỉnh từ $\mathbb{C}_p$) {lean="none: Mathlib có tilt của một vành với định giá của nó, nhưng không có sự đồng nhất với vành của sách cho các số phức p-adic"}
Với các phép toán
$$ (xy)^{(m)} = x^{(m)}y^{(m)} , \qquad (x + y)^{(m)} = \lim_{j \to \infty} (x^{(m + j)} + y^{(m + j)})^{p^j} $$ {#eq:lwit-tilt-sum}
tập $R$ là một miền nguyên và là một vành hoàn chỉnh có đặc số $p$. Hàm $\lvert x \rvert = \lvert x^{(0)} \rvert$ thỏa mãn $\lvert xy \rvert = \lvert x \rvert\lvert y \rvert$ và $\lvert x + y \rvert \leq \max(\lvert x \rvert, \lvert y \rvert)$. Ánh xạ $R \to \mathcal{O}/p\mathcal{O}$, $x \mapsto x^{(0)} + p\mathcal{O}$, là một đồng cấu vành toàn ánh.
:::

::: proof
Gọi $R'$ là tập các dãy $(z_0, z_1, \ldots)$ trong $\mathcal{O}/p\mathcal{O}$ với $z_{m + 1}^p = z_m$. Ánh xạ Frobenius của $\mathcal{O}/p\mathcal{O}$ là một đồng cấu vành, nên $R'$ là một vành với các phép toán theo từng vị trí, và $pR' = 0$. Phép nâng lên lũy thừa bậc $p$ biến $(z_0, z_1, \ldots)$ thành $(z_0^p, z_0, z_1, \ldots)$. Đây là một song ánh, nên $R'$ là hoàn chỉnh.

Phép rút gọn modulo $p$ là một ánh xạ $R \to R'$, và ta chứng tỏ rằng nó là song ánh. Cho $(z_m) \in R'$, và cho $b_m \in \mathcal{O}$ là một phần tử nâng bất kỳ của $z_m$. Khi đó $b_{m + 1}^p \equiv b_m$ modulo $p$. Theo @lem:lwit-congruence, dãy $b_{m + j}^{p^j}$, $j = 0, 1, \ldots$, là một dãy Cauchy, và giới hạn $x^{(m)}$ của nó không phụ thuộc vào các phần tử nâng. Ta có $(x^{(m + 1)})^p = x^{(m)}$ và $x^{(m)} \equiv b_m$ modulo $p$. Do đó $x \in R$ là một nghịch ảnh. Đây là nghịch ảnh duy nhất: nếu $x'$ là một nghịch ảnh khác, ta lấy $b_m = x'^{(m)}$, và dãy này là dãy hằng.

Ta chuyển cấu trúc vành của $R'$ sang $R$. Với tổng của $x$ và $y$, các phần tử $x^{(m)} + y^{(m)}$ là các phần tử nâng, và từ đó ta được @eq:lwit-tilt-sum. Với tích, dãy các phần tử nâng $x^{(m)}y^{(m)}$ đã là một phần tử của $R$. Các quy tắc cho $\lvert x \rvert$ suy ra từ các quy tắc trong $\mathbb{C}_p$, vì $\lvert x^{(j)} + y^{(j)} \rvert^{p^j} \leq \max(\lvert x \rvert, \lvert y \rvert)$. Nếu $xy = 0$ thì $x^{(0)} = 0$ hoặc $y^{(0)} = 0$, và khi đó mọi số hạng của dãy tương ứng đều bằng $0$. Ánh xạ cuối cùng là phép chiếu lên $z_0$, và nó là toàn ánh vì các căn bậc $p$ tồn tại.
:::

::: example ex:lwit-tilt-elements (Hai phần tử của R)
Chọn các căn và đặt $p^\flat = (p, p^{1/p}, p^{1/p^2}, \ldots)$. Đây là một phần tử của vành $R$ đặc số $p$, và giá trị tuyệt đối của nó là $\frac1p$. Vậy $p^\flat$ là một biến đóng vai trò của số $p$.

Chọn các căn của đơn vị và đặt $\varepsilon = (1, \zeta_p, \zeta_{p^2}, \ldots)$. Trong $\mathbb{C}_p$, số hạng đầu tiên là $1$, nhưng $\varepsilon \neq 1$ trong $R$. Cho $p$ lẻ. Theo @eq:lwit-tilt-sum, $(\varepsilon - 1)^{(0)}$ là giới hạn của $(\zeta_{p^j} - 1)^{p^j}$. Ta có $\lvert \zeta_{p^j} - 1 \rvert = p^{-1/(p^{j - 1}(p - 1))}$, nên $\lvert \varepsilon - 1 \rvert = p^{-p/(p - 1)}$.
:::

Bây giờ hai con đường gặp nhau. Vành $R$ là hoàn chỉnh, nên ta có thể lập $W(R)$. Trong @thm:lwit-universal, lấy $A = R$, $B = \mathcal{O}$, $J = p\mathcal{O}$ và ánh xạ $h: R \to \mathcal{O}/p\mathcal{O}$ của mệnh đề trên. Ánh xạ $\tau$ là $x \mapsto x^{(0)}$, vì ánh xạ này là nhân tính và nâng $h$. Do đó có đúng một đồng cấu vành $\theta$ nâng $h$, và
$$ \theta: W(R) \to \mathcal{O} , \qquad \theta\Big( \sum_{i \geq 0} [x_i]\,p^i \Big) = \sum_{i \geq 0} x_i^{(0)}p^i . $$ {#eq:lwit-theta}
Đây là *ánh xạ $\theta$ của Fontaine*. Nó là toàn ánh, vì $h$ là toàn ánh và ta có thể hiệu chỉnh lần lượt theo từng lũy thừa của $p$. Phần tử $[p^\flat] - p$ nằm trong hạt nhân. Nó sinh ra hạt nhân [@fontaine1982; @farguesfontaine2018]. Chúng tôi không chứng minh điều này. Trong $W(R)$, phần tử $p$ và biến $[p^\flat]$ là khác nhau, và $\theta$ làm cho chúng bằng nhau.

Phép dựng này không cần đến toàn bộ $\mathbb{C}_p$. Cho $K$ là một trường có đặc số $0$, đầy đủ với một giá trị tuyệt đối phi Archimedes có $\lvert p \rvert < 1$. Trường này là một *trường perfectoid* nếu giá trị tuyệt đối không rời rạc và phép nâng lên lũy thừa bậc $p$ là toàn ánh trên $\mathcal{O}_K/p\mathcal{O}_K$. Các dãy như trên, nhưng với các số hạng trong $K$, cho một trường hoàn chỉnh và đầy đủ $K^\flat$ có đặc số $p$, gọi là *bản nghiêng* (tilt) của $K$. Hai kết quả sau cho thấy ích lợi của nó, và chúng tôi phát biểu chúng mà không chứng minh [@scholze2012]. Các mở rộng hữu hạn của $K$ và của $K^\flat$ tương ứng với nhau, với cùng bậc. Nói riêng, trường $\mathbb{Q}_p(p, p^{1/p}, p^{1/p^2}, \ldots)$ và trường $\mathbb{F}_p((t))$ có các nhóm Galois tuyệt đối đẳng cấu với nhau. Kết quả thứ hai là một định lý của Fontaine và Wintenberger. Không có mở rộng hữu hạn nào của $\mathbb{Q}_p$ là trường perfectoid, vì giá trị tuyệt đối của nó là rời rạc. Trong $\mathbb{Z}_p$, các số hạng đầu tiên của các dãy @eq:lwit-tilt chỉ là các đại diện Teichmüller, nên các dãy này chỉ lập thành trường nhỏ $\mathbb{F}_p$. Lý thuyết về các trường và vành này nằm trong T14.

::: check chk:lwit-view
1. Hãy tính $(1 + 1)^{(0)}$ trong $R$. Ánh xạ $x \mapsto x^{(0)}$ có cộng tính không?
2. Phần tử nào của $R$ là căn bậc $p$ của $p^\flat$?
3. Ánh xạ $\theta$ có là đơn ánh không?
:::
