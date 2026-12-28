---
title: "Chỉnh hình theo từng biến là đủ"
source: content/N15-several-complex-variables/04-pseudoconvexity/03-plsh-separate.md
source_hash: "c5a550d4"
translator: agent
reviewed_by: ""
---

Mục 1.1 để ngỏ một câu hỏi. Cho $f$ là một hàm trên một tập mở $\Omega \subseteq \mathbb{C}^n$, chỉnh hình theo từng biến riêng lẻ khi các biến khác cố định. Hàm $f$ có chỉnh hình không, khi ta không giả thiết rằng $f$ liên tục hoặc bị chặn?

Với các biến thực, câu trả lời là “không”. Hàm $g(x, y) = \frac{xy}{x^2 + y^2}$ với $g(0, 0) = 0$ giải tích thực theo $x$ với mỗi $y$ cố định, và theo $y$ với mỗi $x$ cố định. Nhưng $g(x, x) = \frac12$ với $x \ne 0$, nên $g$ không liên tục tại 0. Với các số phức, ví dụ này không dùng được: hàm $\frac{zw}{z^2 + w^2}$ có cực điểm theo $z$ tại $\pm i w$. Năm 1906, Hartogs chứng minh rằng hoàn toàn không có ví dụ nào.

::: theorem thm:plsh-separate (Định lý Hartogs về tính giải tích theo từng biến) {lean="none: thư viện không có định lý này"}
Cho $\Omega \subseteq \mathbb{C}^n$ là tập mở. Nếu $f \colon \Omega \to \mathbb{C}$ chỉnh hình theo từng biến thì $f \in \mathcal{O}(\Omega)$. Đây là **định lý Hartogs về tính giải tích theo từng biến**.
:::

Theo phần 2 của @prop:hsev-osgood, ta chỉ cần chỉ ra rằng mỗi điểm của $\Omega$ có một lân cận mà trên đó $f$ bị chặn. Chứng minh làm việc này trong bốn bước.

1. Theo giả thiết quy nạp, $f$ chỉnh hình đồng thời theo các biến $z' = (z_1, \ldots, z_{n-1})$. Định lý Baire cho ta một đa đĩa hẹp mà trên đó $f$ bị chặn. Đa đĩa này hẹp theo $z'$ và có toàn bộ bề rộng theo $z_n$.
2. Trên đa đĩa đó, $f$ là một chuỗi lũy thừa theo $z'$ có các hệ số $c_\nu(z_n)$ chỉnh hình.
3. Với mỗi $z_n$ cố định, chuỗi này hội tụ trên một đa đĩa lớn. Từ đó tại mỗi điểm $z_n$ ta có một cận cho giới hạn trên của $\lvert c_\nu(z_n) \rvert^{1/\lvert \nu \rvert}$.
4. Bổ đề Hartogs cho ta một cận lớn hơn một chút, và cận này đều theo $z_n$ trong một đĩa nhỏ hơn. Vậy chuỗi bị chặn trên một đa đĩa lớn, và đa đĩa này chứa điểm đã cho.

Ba đa đĩa này có trong @fig:plsh-separate.

::: figure fig:plsh-separate {fig=n15-plsh-separate width=0.95 panels=2}
Các đa đĩa trong chứng minh với $n = 2$ và $R = 1$, trong mặt phẳng của $\operatorname{Re} z_1$ và $\operatorname{Re} z_2$. Bên trái: định lý Baire cho ta một tập hẹp quanh $p$, có toàn bộ chiều cao, mà trên đó $f$ bị chặn. Tập mà trên đó mỗi chuỗi riêng lẻ hội tụ thì rộng. Bên phải: bổ đề Hartogs cho ta một cận trên một tập đủ rộng để chứa một lân cận của điểm 0.
:::

::: proof
Ta chứng minh bằng quy nạp theo $n$. Với $n = 1$ thì không có gì phải chứng minh. Cho $n \ge 2$, và giả sử định lý đúng với $n - 1$ biến. Cho trước một điểm của $\Omega$. Sau một phép tịnh tiến, điểm này là 0. Chọn $R > 0$ sao cho mọi $z$ có $\lvert z \rvert_\infty \le R$ thuộc $\Omega$. Với $z' \in \mathbb{C}^{n-1}$, ta viết $\lvert z' \rvert_\infty$ cho số $\lvert z_j \rvert$ lớn nhất, và viết $P'(p, s)$ cho đa đĩa trong $\mathbb{C}^{n-1}$ có tâm $p$ và mọi bán kính bằng $s$.

*Bước 1.* Tập $X = \{ z' : \lvert z' \rvert_\infty \le R \}$ là một không gian mêtric đầy đủ. Với $M = 1, 2, \ldots$, đặt
$$ E_M = \{ z' \in X : \lvert f(z', z_n) \rvert \le M \text{ với mọi } \lvert z_n \rvert \le R \} . $$ {#eq:plsh-baire}
Với $z_n$ cố định, hàm $f(\cdot, z_n)$ chỉnh hình theo từng biến trong $n - 1$ biến ở gần $X$. Theo giả thiết quy nạp, hàm này chỉnh hình, nên liên tục. Do đó $E_M$ là một giao của các tập đóng, và $E_M$ đóng. Với $z' \in X$ cố định, hàm $f(z', \cdot)$ liên tục trên đĩa $\lvert z_n \rvert \le R$, nên bị chặn trên đĩa đó. Điều này có nghĩa là $X$ là hợp của các tập $E_M$. Theo phần 3 của @cor:baire-category, hợp của các phần trong của các tập $E_M$ trù mật trong $X$. Vậy có một $M \ge 1$, một điểm $p$ với $\lvert p \rvert_\infty < \frac R4$ và một số $s > 0$ sao cho $P'(p, s) \subseteq E_M$.

*Bước 2.* Trên $P'(p, s) \times D(0, R)$ ta có $\lvert f \rvert \le M$. Theo phần 2 của @prop:hsev-osgood, $f$ chỉnh hình trên tập này. Theo @thm:hsev-taylor,
$$ f(z', z_n) = \sum_\nu c_\nu(z_n) \, (z' - p)^\nu , \qquad c_\nu(z_n) = \frac{1}{\nu!} \, \partial^\nu f(p, z_n) , $$ {#eq:plsh-series}
trong đó $\nu$ chạy qua các đa chỉ số ứng với $z'$. Theo @thm:hsev-equivalent, các hàm $c_\nu$ chỉnh hình trên $D(0, R)$. Theo ước lượng Cauchy, $\lvert c_\nu \rvert \le M s^{-\lvert \nu \rvert}$ trên đĩa đó.

*Bước 3.* Cố định $z_n \in D(0, R)$. Hàm $f(\cdot, z_n)$ chỉnh hình trên $P'(p, \frac34 R)$, vì đa đĩa này là tập con của $X$. Các hệ số Taylor của hàm này tại $p$ là các số $c_\nu(z_n)$. Vậy chuỗi @eq:plsh-series hội tụ tuyệt đối trên đa đĩa này và có tổng là $f(z', z_n)$. Nói riêng, với $0 < t < \frac34 R$, ta có $\lvert c_\nu(z_n) \rvert \, t^{\lvert \nu \rvert} \le 1$ với mọi $\nu$ trừ hữu hạn đa chỉ số. Với $k \ge 1$, đặt
$$ v_k(z_n) = \max_{\lvert \nu \rvert = k} \frac1k \log \lvert c_\nu(z_n) \rvert , \qquad \log 0 = -\infty . $$ {#eq:plsh-coefficients}
Khi đó $\limsup_k v_k(z_n) \le -\log t$ với mỗi $t < \frac34 R$. Vậy $\limsup_k v_k(z_n) \le -\log(\frac34 R)$ với mỗi $z_n \in D(0, R)$.

*Bước 4.* Các hàm $v_k$ điều hòa dưới trên $D(0, R)$. Thật vậy, $\log \lvert c_\nu \rvert$ điều hòa dưới theo @ex:plsh-log. Nếu $v_k(a) = \frac1k \log \lvert c_\nu(a) \rvert$ với một $\nu$ nào đó thì số này không vượt quá trung bình của $\frac1k \log \lvert c_\nu \rvert$ trên một đường tròn nhỏ quanh $a$, nên không vượt quá trung bình của $v_k$. Cận của bước 2 cho ta $v_k \le \log M - \log s$ với mọi $k$. Vậy ta có thể áp dụng @lem:plsh-hartogs với $c = -\log(\frac34 R)$, tập compact $\lvert z_n \rvert \le \frac R2$ và $\varepsilon = \log \frac32$. Ta được một $k_0$ sao cho
$$ \lvert c_\nu(z_n) \rvert \le \Bigl( \frac2R \Bigr)^{\lvert \nu \rvert} \qquad \text{với } \lvert z_n \rvert \le \tfrac R2 \text{ và } \lvert \nu \rvert \ge k_0 . $$ {#eq:plsh-uniform}
Cho $z' \in P'(p, \frac38 R)$. Với $\lvert \nu \rvert \ge k_0$, số hạng của chuỗi không vượt quá $(\frac34)^{\lvert \nu \rvert}$, và tổng của các số này trên mọi $\nu$ là $4^{n-1}$ theo @eq:hsev-geometric. Hữu hạn số hạng còn lại cũng bị chặn, theo bước 2. Vậy $f$ bị chặn trên $P'(p, \frac38 R) \times D(0, \frac R2)$. Vì $\lvert p \rvert_\infty < \frac R4$ nên tập này chứa mọi $z$ có $\lvert z \rvert_\infty < \frac R8$.
:::

Định lý Baire không cho ta biết $M$ lớn đến mức nào và $s$ nhỏ đến mức nào. Ta không cần biết điều đó: ta chỉ dùng $\log M - \log s$ làm cận chung trong bổ đề Hartogs.

Từ đây trở đi, ta có thể gọi một hàm là chỉnh hình ngay khi hàm đó chỉnh hình theo từng biến. Kiểm tra $f$ trên một họ đường thẳng nhỏ hơn thì không đủ. Hàm $f(z, w) = 1$ với $zw = 0$ và $f(z, w) = 0$ với $zw \ne 0$ chỉnh hình trên đường thẳng $w = 0$ và trên đường thẳng $z = 0$. Nhưng trên đường thẳng $w = 1$, hàm này không liên tục tại $z = 0$.

::: check chk:plsh-separate
1. Chứng minh dùng ở chỗ nào việc đĩa của $z_n$ trong $E_M$ có toàn bộ bán kính $R$, chứ không chỉ một bán kính nào đó?
2. Vì sao cần định lý cho $n - 1$ biến để thấy rằng $E_M$ đóng?
3. Cho $f$ là một hàm trên $\mathbb{C}^2$ là đa thức của $z$ với mỗi $w$ cố định, và là đa thức của $w$ với mỗi $z$ cố định. Định lý nào nói rằng $f$ chỉnh hình?
:::
