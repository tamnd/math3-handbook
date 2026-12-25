---
title: "Định lý Dirichlet"
source: content/T2-algebraic-number-theory/07-unit-theorem/03-unth-dirichlet.md
source_hash: "16ea00e8"
translator: agent
reviewed_by: ""
---

Dàn các phần tử khả nghịch có nhiều nhất $r$ hướng độc lập. Bây giờ ta chứng tỏ rằng nó có đúng $r$ hướng. Ta cần các phần tử khả nghịch, và nguồn phần tử duy nhất mà ta có là định lý Minkowski. Nó cho các số nguyên có chuẩn nhỏ, chứ không cho các phần tử khả nghịch. Con đường từ cái thứ nhất tới cái thứ hai là một mẹo cũ: chỉ có hữu hạn iđêan có chuẩn nhỏ. Vậy trong vô hạn số nguyên có chuẩn nhỏ, có hai số sinh ra cùng một iđêan, và thương của chúng là một phần tử khả nghịch.

## Các hộp dài và mảnh

Cố định một phép nhúng $\sigma_k$. Ta tìm một phần tử khả nghịch lớn tại $\sigma_k$ và nhỏ tại mọi phép nhúng khác. Vì vậy ta dùng các hộp dài theo hướng $k$ và mảnh theo các hướng khác, tất cả có cùng thể tích, như trong @fig:unth-boxes.

::: figure fig:unth-boxes {fig=t2-unth-boxes width=0.85}
Các hộp có cùng diện tích với $K = \mathbb{Q}(\sqrt2)$. Các chấm là các điểm $(\alpha, \alpha')$ với $\alpha \in \mathbb{Z}[\sqrt2]$. Mỗi hộp mảnh hơn và dài hơn hộp trước, và mỗi hộp chứa một điểm của dàn khác $0$. Chuẩn của các điểm này bị chặn bởi diện tích, nên chỉ có hữu hạn iđêan xuất hiện.
:::

::: lemma lem:unth-one-large (Một phần tử khả nghịch lớn tại một phép nhúng)
Cho $r \geq 1$ và $1 \leq k \leq r_1 + r_2$. Có một phần tử khả nghịch $\varepsilon$ của $K$ với
$$ \lvert\sigma_i(\varepsilon)\rvert < 1 \quad \text{với mọi } i \neq k , \qquad \lvert\sigma_k(\varepsilon)\rvert > 1 . $$
:::

::: proof
Cho $C = (2/\pi)^{r_2}\sqrt{\lvert d_K \rvert}$. Trước hết ta chứng tỏ: với mỗi $\alpha \in \mathcal{O}_K$ khác không, có một $\beta \in \mathcal{O}_K$ khác không với
$$ \lvert\sigma_i(\beta)\rvert < \lvert\sigma_i(\alpha)\rvert \ \text{ với mọi } i \neq k , \qquad \lvert\operatorname{N}(\beta)\rvert \leq C . $$ {#eq:unth-next}
Đặt $c_i = \frac12\lvert\sigma_i(\alpha)\rvert$ với $i \neq k$. Các số này dương. Chọn $c_k > 0$ sao cho $\prod_i c_i^{e_i} = C$, với các $e_i$ của @def:unth-log. Theo @prop:geon-box, cho iđêan $\mathcal{O}_K$ có chuẩn $1$, có $\beta \neq 0$ trong $\mathcal{O}_K$ với $\lvert\sigma_i(\beta)\rvert \leq c_i$ với mọi $i$. Vậy $\lvert\sigma_i(\beta)\rvert < \lvert\sigma_i(\alpha)\rvert$ với $i \neq k$, và $\lvert\operatorname{N}(\beta)\rvert = \prod_i\lvert\sigma_i(\beta)\rvert^{e_i} \leq C$.

Bắt đầu với $\alpha_1 = 1$ và lặp lại bước này. Ta được một dãy $\alpha_1, \alpha_2, \dots$ các phần tử khác không của $\mathcal{O}_K$. Các giá trị tuyệt đối của chúng tại mỗi $\sigma_i$ với $i \neq k$ giảm dần, và chuẩn của $\alpha_2, \alpha_3, \dots$ có giá trị tuyệt đối nhiều nhất là $C$. Iđêan $(\alpha_j)$ có chuẩn $\lvert\operatorname{N}(\alpha_j)\rvert$ (@prop:idfn-norm-principal), và chỉ có hữu hạn iđêan có chuẩn nhiều nhất là $C$ (@prop:idfn-finite). Vậy $(\alpha_j) = (\alpha_l)$ với một cặp $j < l$ nào đó. Khi đó $\varepsilon = \alpha_l/\alpha_j$ là một phần tử khả nghịch, và $\lvert\sigma_i(\varepsilon)\rvert < 1$ với mọi $i \neq k$. Tích $\prod_i\lvert\sigma_i(\varepsilon)\rvert^{e_i} = \lvert\operatorname{N}(\varepsilon)\rvert$ là $1$. Vì $r \geq 1$ nên có ít nhất một chỉ số $i \neq k$, do đó $\lvert\sigma_k(\varepsilon)\rvert > 1$.
:::

::: lean lem:unth-one-large
:::

## Hạng

Bổ đề cho $r + 1$ phần tử khả nghịch, mỗi $k$ ứng với một phần tử. Trong ma trận các lôgarit của chúng, đường chéo dương và mọi phần tử khác âm. Mẫu dấu này là đủ.

::: lemma lem:unth-dominant (Một ma trận có các tổng hàng dương)
Cho $A = (a_{ij})$ là một ma trận thực $m \times m$ với $a_{ij} \leq 0$ khi $i \neq j$ và $\sum_j a_{ij} > 0$ với mọi $i$. Khi đó $\det A \neq 0$.
:::

::: proof
Giả sử rằng $Ax = 0$ với $x \neq 0$. Cho $x_i$ là một tọa độ có giá trị tuyệt đối lớn nhất, và chia $x$ cho nó. Khi đó $x_i = 1$ và $x_j \leq 1$ với mọi $j$. Với $j \neq i$ ta được $a_{ij}x_j \geq a_{ij}$, nên
$$ 0 = \sum_j a_{ij}x_j \geq \sum_j a_{ij} > 0 , $$
một mâu thuẫn.
:::

::: lean lem:unth-dominant
:::

::: theorem thm:unth-dirichlet (Định lý Dirichlet về các phần tử khả nghịch)
Cho $K$ là một trường số có ký số $(r_1, r_2)$ và $r = r_1 + r_2 - 1$. Khi đó $\Lambda_K = \operatorname{Log}_K(\mathcal{O}_K^{\times})$ được sinh bởi một cơ sở của không gian vectơ thực $H$. Vậy nó tự do có hạng $r$, và
$$ \mathcal{O}_K^{\times} \cong \mu_K \times \mathbb{Z}^r . $$
:::

::: proof
Theo @prop:unth-discrete, $\Lambda_K = \mathbb{Z}v_1 + \dots + \mathbb{Z}v_s$ với các $v_i \in H$ độc lập tuyến tính và $s \leq r$. Nếu $r = 0$ thì $s = 0$ và không còn gì phải chứng minh. Cho $r \geq 1$. Với $k = 1, \dots, r$, cho $\varepsilon_k$ là một phần tử khả nghịch như trong @lem:unth-one-large, và cho $A$ là ma trận $r \times r$ có hàng $k$ gồm $r$ tọa độ đầu của $\operatorname{Log}_K(\varepsilon_k)$. Các phần tử của nó ngoài đường chéo là âm. Tổng của cả $r + 1$ tọa độ là $0$, nên tổng của $r$ tọa độ đầu là số đối của tọa độ cuối. Tọa độ cuối âm, vì $k \neq r + 1$. Vậy mỗi hàng của $A$ có tổng dương, và $\det A \neq 0$ theo @lem:unth-dominant. Do đó các vectơ $\operatorname{Log}_K(\varepsilon_1), \dots, \operatorname{Log}_K(\varepsilon_r)$ của $\Lambda_K$ độc lập tuyến tính. Điều này chứng tỏ $s \geq r$. Vậy $s = r$, và $v_1, \dots, v_r$ là một cơ sở của $H$.

Đẳng cấu là @eq:unth-form: phần tử khả nghịch $\zeta\varepsilon_1^{k_1}\cdots\varepsilon_r^{k_r}$ đi tới $(\zeta, k_1, \dots, k_r)$, trong đó bây giờ $\operatorname{Log}_K(\varepsilon_i) = v_i$.
:::

::: lean thm:unth-dirichlet
:::

Đây là **định lý Dirichlet về các phần tử khả nghịch**. Số $r$ là *hạng của nhóm các phần tử khả nghịch* của $K$. Nó phụ thuộc vào ký số và không phụ thuộc vào điều gì khác của trường. @fig:unth-table liệt kê các trường hợp có bậc nhiều nhất là $4$.

::: figure fig:unth-table {fig=t2-unth-table width=0.8}
Hạng $r = r_1 + r_2 - 1$ của nhóm các phần tử khả nghịch với mỗi ký số có bậc nhiều nhất là $4$, mỗi ký số với một trường. Một chấm đặc chỉ một phép nhúng thực, và một vòng tròn chỉ một cặp phép nhúng phức. Hạng bằng số dấu trừ đi một.
:::

::: example ex:unth-ranks (Bốn trường)
1. Một trường bậc hai thực có $r = 1$. Các phần tử khả nghịch của nó là $\pm\varepsilon^k$ với một phần tử khả nghịch $\varepsilon$, như ta đã thấy với $\mathbb{Q}(\sqrt2)$.
2. $\mathbb{Q}(\sqrt[3]2)$ có ký số $(1, 1)$, nên lại có $r = 1$. Mọi phần tử khả nghịch là $\pm\varepsilon^k$.
3. Đa thức $f = x^3 + x^2 - 2x - 1$ có các giá trị $f(-2) = -1$, $f(-1) = 1$, $f(0) = -1$ và $f(2) = 7$. Vậy nó có ba nghiệm thực. Trường $\mathbb{Q}(a)$ với $f(a) = 0$ có ký số $(3, 0)$ và $r = 2$.
4. Chương 3 đã gặp các số $s - t\theta$ có chuẩn $1$, trong đó $\theta$ là một nghiệm của $x^3 - 9x - 2$ (@eq:idfn-thue). Đa thức này âm tại $-3$, dương tại $-1$, âm tại $0$ và dương tại $4$. Vậy cả ba phép nhúng đều thực và $r = 2$. Các phần tử khả nghịch có chuẩn $1$ là $\varepsilon_1^{k}\varepsilon_2^{l}$ với hai phần tử khả nghịch $\varepsilon_1, \varepsilon_2$ có chuẩn $1$. Để giải @eq:idfn-thue, ta phải tìm các số mũ $k, l$ mà với chúng hệ số của $\theta^2$ là $0$. Đó là một bài toán khó hơn, và định lý này không giải nó.
:::

Chứng minh này không phải là một cách tính tốt. Nó không nói ta phải chờ bao lâu cho tới khi hai trong các iđêan $(\alpha_j)$ bằng nhau, và các $\varepsilon_k$ không nhất thiết sinh ra các phần tử khả nghịch modulo $\mu_K$. @sec:unth-finding trở lại vấn đề này.

::: check chk:unth-dirichlet
1. Tìm hạng của nhóm các phần tử khả nghịch của $\mathbb{Q}(\sqrt[4]2)$, của $\mathbb{Q}(\zeta_5)$ và của một trường hoàn toàn thực có bậc $n$.
2. Chứng minh của @lem:unth-one-large thất bại ở đâu với $K = \mathbb{Q}(\sqrt{-5})$?
3. Cho một ma trận thực $2 \times 2$ có các phần tử âm ngoài đường chéo và các tổng hàng $0$ mà định thức là $0$. Bước nào của chứng minh của @lem:unth-dominant thất bại?
:::
