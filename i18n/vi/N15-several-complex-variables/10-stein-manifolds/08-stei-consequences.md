---
title: "Các hệ quả"
source: content/N15-several-complex-variables/10-stein-manifolds/08-stei-consequences.md
source_hash: "e1294885"
translator: agent
reviewed_by: ""
---

Định lý B làm cho một nhóm $H^1$ bằng $0$, và do đó một bài toán địa phương có nghiệm toàn cục. Ta đi qua các bài toán của @sec:stei-opening, rồi hỏi còn lại gì khi bó không mạch lạc.

## Thác triển và phép chia

Cho $A$ là một tập giải tích đóng trong một đa tạp phức $X$. Một *hàm chỉnh hình trên $A$* là một hàm $g : A \to \mathbb{C}$ mà ở gần mỗi điểm của $A$ là thu hẹp của một hàm chỉnh hình trên một tập mở của $X$. Các hàm này là các lát cắt của $\mathcal{O}_X/\mathcal{I}_A$.

::: corollary cor:stei-extension (Thác triển) {lean="none: dựa trên thm:stei-b"}
Cho $A$ là một tập giải tích đóng trong một đa tạp Stein $X$.

1. Mỗi hàm chỉnh hình trên $A$ là thu hẹp của một $f \in \mathcal{O}(X)$ nào đó.
2. Với mỗi $x \in X \setminus A$, có $f \in \mathcal{O}(X)$ với $f = 0$ trên $A$ và $f(x) = 1$. Vậy $A$ là tập các không điểm chung của các hàm trong $\mathcal{O}(X)$. Ở gần mỗi tập compact, hữu hạn hàm trong số đó là đủ.
:::

::: proof
Bó $\mathcal{I}_A$ mạch lạc theo @thm:ochr-cartan. Vậy dãy $\mathcal{O}(X) \to (\mathcal{O}_X/\mathcal{I}_A)(X) \to H^1(X, \mathcal{I}_A) = 0$ là khớp, và đây là phần 1. Đối với phần 2, thớ của $\mathcal{I}_A$ tại $x \notin A$ là $\mathcal{O}_{X, x}$. Theo Định lý A, thớ này được sinh ra bởi các mầm của các lát cắt toàn cục của $\mathcal{I}_A$. Không phải mọi lát cắt đó đều triệt tiêu tại $x$. Vậy có một lát cắt có giá trị $1$ tại $x$. Với một tập compact $K$, ta chọn hữu hạn lát cắt toàn cục sinh ra $\mathcal{I}_A$ tại mỗi điểm của $K$ (@lem:ochr-near). Khi đó chúng cũng sinh ra $\mathcal{I}_A$ ở gần $K$, và ở gần $K$, $A$ là tập các không điểm chung của chúng.
:::

Một tập giải tích được xác định bởi các phương trình ở gần mỗi điểm (@def:aset-analytic). Trong một đa tạp Stein, và do đó trong mỗi miền chỉnh hình trong $\mathbb{C}^n$, các phương trình toàn cục là đủ.

::: example ex:stei-hyperbola (Thác triển từ một hyperbol)
Cho $A = \{zw = 1\} \subseteq \mathbb{C}^2$. Qua ánh xạ $z \mapsto (z, 1/z)$, tập này là một bản sao của $\mathbb{C} \setminus \{0\}$. Vậy một hàm chỉnh hình trên $A$ là một chuỗi Laurent $g = \sum_{k \in \mathbb{Z}} c_kz^k$ hội tụ với mọi $z \ne 0$. Trên $A$ ta có $z^{-k} = w^k$. Vậy
$$ f(z, w) = \sum_{k \ge 0} c_kz^k + \sum_{k \ge 1} c_{-k}w^k $$
là một thác triển lên $\mathbb{C}^2$. Với $g = e^{z + 1/z}$, ta cũng có thể lấy $f = e^{z + w}$. Hai thác triển này khác nhau một bội của $zw - 1$.

Đa tạp $\mathbb{C}^2 \setminus \{0\}$ không phải là đa tạp Stein. Trong đa tạp này, cho $A = \{w = 0\}$ và $g = 1/z$. Một thác triển $f$ sẽ chỉnh hình trên cả $\mathbb{C}^2$ theo @cor:hart-isolated. Khi đó $f(z, 0) = 1/z$ sẽ bị chặn ở gần $z = 0$. Vậy không có thác triển nào.
:::

::: corollary cor:stei-division (Phép chia) {lean="none: dựa trên thm:stei-b"}
Cho $X$ là một đa tạp Stein và $f_1, \dots, f_m \in \mathcal{O}(X)$. Cho $g \in \mathcal{O}(X)$ sao cho tại mỗi $x \in X$, mầm của $g$ thuộc iđêan của $\mathcal{O}_{X, x}$ do $f_1, \dots, f_m$ sinh ra. Khi đó $g = \sum_j a_jf_j$ với $a_j \in \mathcal{O}(X)$. Nói riêng, nếu $f_1, \dots, f_m$ không có không điểm chung, thì $\sum_j a_jf_j = 1$ với các $a_j \in \mathcal{O}(X)$ nào đó.
:::

::: proof
Gọi $\mathcal{J}$ là bó iđêan do các $f_j$ sinh ra, và $\mathcal{R}$ là hạt nhân của $\mathcal{O}_X^m \to \mathcal{J}$. Cả hai mạch lạc theo @cor:ochr-calculus, nên $H^1(X, \mathcal{R}) = 0$ và $\mathcal{O}(X)^m \to \mathcal{J}(X)$ là toàn ánh. Giả thiết nói rằng $g \in \mathcal{J}(X)$. Nếu các $f_j$ không có không điểm chung, thì $\mathcal{J} = \mathcal{O}_X$, và ta có thể lấy $g = 1$.
:::

Phần 3 của @lem:stei-polyhedron đúng với các tập compact tổng quát hơn.

::: corollary cor:stei-compact (Các hệ số ở gần một tập compact) {lean="none: dựa trên thm:stei-b"}
Cho $K$ là một tập compact trong một đa tạp phức, sao cho mỗi lân cận của $K$ chứa một lân cận mở của $K$ là đa tạp Stein. Cho $\mathcal{F}$ là một bó mạch lạc ở gần $K$, và cho $s_1, \dots, s_p$ là các lát cắt ở gần $K$ sinh ra thớ $\mathcal{F}_x$ với mỗi $x \in K$. Khi đó mỗi lát cắt $s$ của $\mathcal{F}$ ở gần $K$ là $\sum_i c_is_i$ ở gần $K$ với các hàm $c_i$ chỉnh hình ở gần $K$.
:::

::: proof
Theo @lem:ochr-near, các $s_i$ sinh ra $\mathcal{F}$ trên một lân cận của $K$. Lân cận này chứa một tập mở $U \supseteq K$ là đa tạp Stein mà trên đó $s$ xác định. Hạt nhân $\mathcal{R}$ của $\mathcal{O}^p \to \mathcal{F}$ trên $U$ mạch lạc. Vậy $H^1(U, \mathcal{R}) = 0$, và $\mathcal{O}(U)^p \to \mathcal{F}(U)$ là toàn ánh.
:::

Một đa đĩa đóng $\{|z_j| \le r_j\}$ là một tập $K$ như vậy, vì các đa đĩa mở có bán kính lớn hơn một chút là đa tạp Stein.

## Không điểm, phân thớ đường thẳng và tôpô

Gọi $\mathcal{O}^\ast$ là bó các hàm chỉnh hình không có không điểm, với phép nhân. Bó này không phải là một môđun trên $\mathcal{O}$, và Định lý B không nói gì về nó. Ánh xạ $f \mapsto e^{2\pi if}$ cho ta *dãy mũ*
$$ 0 \to \mathbb{Z} \to \mathcal{O} \to \mathcal{O}^\ast \to 1 . $$ {#eq:stei-exponential}
Dãy này khớp: ở gần một điểm $a$, một hàm $g$ không có không điểm là $e^{2\pi if}$, vì $g/g(a)$ gần $1$ và có lôgarit. Hạt nhân gồm các hàm hằng địa phương có giá trị trong $\mathbb{Z}$. Đối với bó $\mathcal{C}$ các hàm phức liên tục, có cùng một dãy như vậy $0 \to \mathbb{Z} \to \mathcal{C} \to \mathcal{C}^\ast \to 1$.

*Dữ kiện của bài toán Cousin thứ hai* là một phủ mở $(U_j)$ của $X$ và các hàm phân hình $f_j$ trên $U_j$, không đồng nhất bằng $0$ trên bất kỳ thành phần nào của $U_j$, sao cho $g_{jk} = f_j/f_k$ thuộc $\mathcal{O}^\ast(U_j \cap U_k)$. Trong @sec:lvpb-cousin-two, các $f_j$ chỉnh hình. Ta muốn có $f = f_jh_j$ trên $U_j$ với $h_j \in \mathcal{O}^\ast(U_j)$, để $f$ có cùng các không điểm và cực điểm như mỗi $f_j$. Các $h_j$ phải thỏa mãn $h_k/h_j = g_{jk}$. Vậy có nghiệm khi và chỉ khi lớp của $(g_{jk})$ bằng $1$ trong $\check H^1((U_j), \mathcal{O}^\ast)$, và nhóm này là một nhóm con của $H^1(X, \mathcal{O}^\ast)$ theo @prop:grss-cech-h1. Cùng các hàm $g_{jk}$ này dán các tích $U_j \times \mathbb{C}$ thành một *phân thớ đường thẳng chỉnh hình*, và $H^1(X, \mathcal{O}^\ast)$ là nhóm các phân thớ đường thẳng, sai khác đẳng cấu.

::: theorem thm:stei-picard (Phân thớ đường thẳng trên một đa tạp Stein) {lean="none: dựa trên thm:stei-b"}
Cho $X$ là một đa tạp Stein.

1. Các dãy mũ cho ta các đẳng cấu $H^1(X, \mathcal{O}^\ast) \cong H^2(X, \mathbb{Z}) \cong H^1(X, \mathcal{C}^\ast)$.
2. Dữ kiện $(f_j)$ của bài toán Cousin thứ hai có nghiệm khi và chỉ khi có các hàm liên tục $h_j : U_j \to \mathbb{C} \setminus \{0\}$ với $h_k/h_j = f_j/f_k$ trên $U_j \cap U_k$. Nếu $H^2(X, \mathbb{Z}) = 0$, thì mọi dữ kiện đều có nghiệm.
:::

::: proof
Dãy khớp dài của @eq:stei-exponential chứa
$$ H^1(X, \mathcal{O}) \to H^1(X, \mathcal{O}^\ast) \to H^2(X, \mathbb{Z}) \to H^2(X, \mathcal{O}) . $$ {#eq:stei-chern}
Hai nhóm ngoài cùng bằng $0$ theo Định lý B. Bó $\mathcal{C}$ là một môđun trên các hàm trơn, nên $H^q(X, \mathcal{C}) = 0$ với $q \ge 1$ theo @lem:stei-fine. Từ đó ta được đẳng cấu thứ hai. Phép bao hàm $\mathcal{O} \to \mathcal{C}$ đưa dãy này vào dãy kia. Vậy ánh xạ $H^1(X, \mathcal{O}^\ast) \to H^1(X, \mathcal{C}^\ast)$ cũng là một đẳng cấu. Lớp của $(g_{jk})$ bằng $1$ trong nhóm này khi và chỉ khi nó bằng $1$ trong nhóm kia, và đây là phần 2.
:::

Vậy một bài toán về các hàm chỉnh hình có nghiệm nếu không có trở ngại đối với các hàm liên tục. Để dùng điều này, ta tính một số nhóm $H^2(X, \mathbb{Z})$.

::: lemma lem:stei-annuli (Bó hằng trên các tập đơn giản) {lean="none: dựa trên lem:stei-slices và thm:drvf-mayer-vietoris"}
Cho $M$ là một nhóm abel. Cho $B$ là một hộp mở trong một $\mathbb{R}^{2m}$ nào đó, trong đó các cạnh có độ dài vô hạn được cho phép. Cho $R$ và $R'$ là các hình vành khăn mở $\{r_1 < |z| < r_2\}$ với $0 \le r_1 < r_2 \le \infty$.

1. Ta có $H^q(B, M) = 0$ với $q \ge 1$.
2. Ta có $H^1(B \times R, M) \cong M$ và $H^q(B \times R, M) = 0$ với $q \ge 2$.
3. Ta có $H^2(R \times R', M) \cong M$ và $H^q(R \times R', M) = 0$ với $q \ge 3$.
:::

::: proof
*Phần 1.* Hộp $B$ là hợp của các hộp mở $B_1 \subseteq B_2 \subseteq \dots$ với các hộp đóng $K_\nu$ ở giữa, tức là $B_\nu \subseteq K_\nu \subseteq B_{\nu + 1}$. Theo @lem:stei-slices, các ánh xạ $H^q(B_{\nu + 1}, M) \to H^q(B_\nu, M)$ bằng $0$ với $q \ge 1$. Với $q = 0$, chúng là ánh xạ đồng nhất của $M$. Như trong các Bước 1 và 2 của chứng minh của @thm:stei-b, ta được $H^q(B, M) = 0$ với $q \ge 1$. Với $q = 1$, ta dùng việc giới hạn dẫn xuất của một tháp các toàn ánh bằng $0$.

*Các tích với một hộp.* Cho $Z$ là $B$ hoặc $R'$, và cho $J$ là một hộp mở trong $\mathbb{R}^2$. Phép chiếu $Z \times J \to Z$ cảm sinh các đẳng cấu $H^q(Z, M) \to H^q(Z \times J, M)$. Với $Z = B$, đây là phần 1. Với $Z = R'$, ta dùng tọa độ cực với $\log|z|$ thay cho $|z|$. Vậy $R'$ là tích của một khoảng và một đường tròn. Ta phủ đường tròn bằng hai cung mở có giao gồm hai cung. Khi đó $R' = V_1 \cup V_2$, và $V_1$, $V_2$ cùng hai phần của $V_1 \cap V_2$ đồng phôi với các hộp. Phép chiếu đưa dãy của @thm:drvf-mayer-vietoris đối với $V_1$ và $V_2$ vào dãy đối với $V_1 \times J$ và $V_2 \times J$. Theo trường hợp của một hộp và bổ đề năm (@thm:chcx-five), ta được các đẳng cấu đối với $R'$.

*Phần 2 và 3.* Viết $h^q = H^q(Z, M)$. Tương tự, $R = V_1 \cup V_2$, và $Z \times V_1$, $Z \times V_2$ cùng hai phần của $Z \times (V_1 \cap V_2)$ có đối đồng điều $h^q$ qua phép chiếu xuống $Z$. Với sự đồng nhất này, ánh xạ $H^q(Z \times V_1) \oplus H^q(Z \times V_2) \to H^q(Z \times (V_1 \cap V_2))$ trong dãy Mayer-Vietoris là
$$ h^q \oplus h^q \to h^q \oplus h^q , \qquad (a, b) \mapsto (a - b, a - b) . $$
Hạt nhân và đối hạt nhân của ánh xạ này đẳng cấu với $h^q$. Do đó có một dãy khớp $0 \to h^{q - 1} \to H^q(Z \times R, M) \to h^q \to 0$. Với $Z = B$, ta có $h^0 = M$ và $h^q = 0$ với $q \ge 1$, nên phần 2 được suy ra. Với $Z = R'$, phần 2 cho ta $h^0 = h^1 = M$ và $h^q = 0$ với $q \ge 2$, nên phần 3 được suy ra.
:::

Nói riêng, $H^2(\mathbb{C}^n, \mathbb{Z}) = 0$. Vậy mỗi bài toán Cousin thứ hai trên $\mathbb{C}^n$ đều có nghiệm. Trên tích của hai hình vành khăn, điều này sai.

::: example ex:stei-oka (Ví dụ của Oka dưới dạng một lớp)
Cho $X = \{(z, w) : \frac34 < |z| < \frac54, \, \frac34 < |w| < \frac54\}$. Đây là tích của hai hình vành khăn, nên $X$ là một miền chỉnh hình và $H^2(X, \mathbb{Z}) \cong \mathbb{Z}$. Đường cong $\{w = z + 1\}$ gặp $X$ tại những điểm mà $\frac34 < |z|, |z + 1| < \frac54$. Không có $z$ thực nào thỏa mãn điều kiện này. Với $z > \frac34$, ta có $z + 1 > \frac54$. Với $-1 \le z < 0$, các số $|z|$ và $|z + 1|$ có tổng bằng $1$, và với $z < -1$, chúng khác nhau $1$. Vậy đường cong có hai phần trong $X$, một phần với $\operatorname{Im} z > 0$ và một phần với $\operatorname{Im} z < 0$. Cả hai đều đóng trong $X$. Gọi $D$ là phần thứ nhất. Phần này chứa điểm $p = (e^{2\pi i/3}, e^{\pi i/3})$.

Ta tìm một hàm có các không điểm cấp $1$ trên $D$ và không có không điểm nào khác. Dữ kiện là $f_1 = w - z - 1$ trên $U_1 = X \setminus \{w = z + 1, \operatorname{Im} z < 0\}$ và $f_2 = 1$ trên $U_2 = X \setminus D$. Giả sử có một nghiệm theo nghĩa liên tục: một hàm liên tục $f$ trên $X$ bằng $f_1h_1$ trên $U_1$ và bằng $h_2$ trên $U_2$, với các $h_j$ liên tục không có không điểm. Xét $f$ trên hình xuyến $|z| = |w| = 1$. Hình xuyến này chỉ gặp $D$ tại $p$, vì từ $|z| = |z + 1| = 1$ ta được $z = e^{\pm 2\pi i/3}$. Cắt hình xuyến thành một hình vuông có $p$ ở bên trong. Hàm $f$ không có không điểm trên biên của hình vuông. Hai cạnh đối diện mang cùng các giá trị và được đi qua theo hai chiều ngược nhau. Vậy số vòng quay của $f$ dọc theo biên bằng $0$. Trong hình vuông bỏ đi $p$, biên có thể được biến dạng thành một đường tròn nhỏ quanh $p$. Trên đường tròn đó, $h_1$ có số vòng quay $0$. Tại $p$, đặt $z = e^{2\pi i/3 + i\alpha}$ và $w = e^{\pi i/3 + i\beta}$. Khi đó
$$ w - z - 1 = i\bigl(e^{\pi i/3}\beta - e^{2\pi i/3}\alpha\bigr) + \text{các số hạng bậc cao hơn} , $$ {#eq:stei-oka-local}
và phần tuyến tính là một đẳng cấu $\mathbb{R}^2 \to \mathbb{C}$. Vậy $f_1$ có số vòng quay $1$ hoặc $-1$ dọc theo đường tròn nhỏ. Điều này mâu thuẫn với số vòng quay $0$ của $f$ dọc theo cạnh.

Vậy lớp của $D$ trong $H^2(X, \mathbb{Z}) \cong \mathbb{Z}$ khác $0$, và cũng không có nghiệm chỉnh hình. Đối với các không điểm cấp $k \ge 1$ trên $D$, các số vòng quay là $\pm k$ và $0$. Vậy không có bội nào của $D$ có nghiệm.
:::

## Các hệ số phức

::: corollary cor:stei-topology (Tôpô của một đa tạp Stein) {lean="none: dựa trên thm:stei-b"}
Cho $X$ là một đa tạp Stein có số chiều $n$. Khi đó $H^q(X, \mathbb{C})$ là nhóm các $q$-dạng chỉnh hình đóng trên $X$ modulo các dạng khớp $d\eta$ với $\eta$ chỉnh hình. Nói riêng, $H^q(X, \mathbb{C}) = 0$ với $q > n$.
:::

::: proof
Xét dãy các bó
$$ 0 \to \mathbb{C} \to \mathcal{O} \xrightarrow{d} \Omega^1 \xrightarrow{d} \Omega^2 \to \dots \to \Omega^n \to 0 . $$ {#eq:stei-de-rham}
Ta chỉ ra rằng dãy này khớp. Một hàm với $df = 0$ là hằng địa phương. Cho $\omega$ là một dạng chỉnh hình đóng bậc $q \ge 1$ trên một hình cầu quanh $0$ trong một bản đồ, và đặt $H(z, t) = tz$. Khi đó $H^\ast dz_j = t \, dz_j + z_j \, dt$, nên $H^\ast\omega = \alpha_t + dt \wedge \beta_t$, trong đó $\alpha_t$ và $\beta_t$ là các dạng theo các $dz_j$ với các hệ số chỉnh hình theo $z$. Công thức đồng luân (@lem:drc-homotopy-formula) cho ta $\omega = d\int_0^1\beta_t \, dt$, và $\int_0^1\beta_t \, dt$ là một dạng chỉnh hình. Vậy dãy này khớp. Trong một bản đồ, $\Omega^q$ là $\mathcal{O}^N$ với $N = \binom{n}{q}$, nên nó mạch lạc và $H^i(X, \Omega^q) = 0$ với $i \ge 1$. Theo @thm:drvf-acyclic, các lát cắt toàn cục của dãy này tính được $H^q(X, \mathbb{C})$.
:::

Khi xem là một đa tạp trơn, $X$ có số chiều $2n$, và chỉ một nửa số bậc có thể xuất hiện. Với $X = (\mathbb{C} \setminus \{0\})^2$, bậc $2$ thật sự xuất hiện, theo @lem:stei-annuli. Dạng $\frac{dz}{z} \wedge \frac{dw}{w}$ cho ta một lớp khác $0$.

## Chiều đảo

::: theorem thm:stei-serre (Serre) {lean="none: thư viện không có đa tạp Stein, cũng không có bó giải tích mạch lạc"}
Cho $X$ là một đa tạp phức sao cho $H^1(X, \mathcal{I}) = 0$ với mỗi bó iđêan mạch lạc $\mathcal{I} \subseteq \mathcal{O}_X$. Khi đó $X$ là một đa tạp Stein.
:::

::: proof
Cho $D \subseteq X$ là một tập đóng và rời rạc. Với $x \in D$, gọi $\mathfrak{m}_x \subseteq \mathcal{O}_{X, x}$ là iđêan tối đại. Gọi $\mathcal{I}$ là bó các hàm có mầm tại mỗi $x \in D$ thuộc $\mathfrak{m}_x^2$. Trong một bản đồ quanh $x \in D$, bó này được sinh ra bởi các tích của hai tọa độ, và ở ngoài $D$, nó là $\mathcal{O}_X$. Vậy nó mạch lạc. Các lát cắt của $\mathcal{O}_X/\mathcal{I}$ là các họ trong $\prod_{x \in D}\mathcal{O}_{X, x}/\mathfrak{m}_x^2$. Theo giả thiết, ánh xạ
$$ \mathcal{O}(X) \to \prod_{x \in D}\mathcal{O}_{X, x}/\mathfrak{m}_x^2 $$ {#eq:stei-jets}
là toàn ánh. Vậy có $f \in \mathcal{O}(X)$ với các giá trị và các đạo hàm cấp một cho trước tại mọi điểm của $D$.

*Các điểm và các tọa độ.* Với $D = \{x, y\}$, ta được $f$ với $f(x) = 0$ và $f(y) = 1$. Với $D = \{x\}$, ta được $f_1, \dots, f_n$ có các vi phân tại $x$ là các vi phân của các tọa độ trong một bản đồ. Theo @thm:hsev-inverse, chúng tạo thành một bản đồ ở gần $x$.

*Các bao.* Cho $K \subseteq X$ compact. Bao $\hat K_X$ đóng, vì nó được cho bởi các điều kiện $|f| \le \max_K|f|$ với $f \in \mathcal{O}(X)$. Giả sử bao này không compact. Cho $L_1 \subseteq L_2 \subseteq \dots$ là các tập compact có hợp là $X$, mỗi tập là tập con của phần trong của tập tiếp theo (@lem:pou-compact-exhaustion). Không có $L_k$ nào chứa $\hat K_X$. Vậy ta có thể chọn các điểm phân biệt $x_k \in \hat K_X \setminus L_k$. Mỗi $L_k$ chỉ chứa hữu hạn điểm trong số đó, nên $D = \{x_1, x_2, \dots\}$ đóng và rời rạc. Vậy có $f \in \mathcal{O}(X)$ sao cho $f(x_k) = k$ với mọi $k$. Nhưng $|f(x_k)| \le \max_K|f|$ vì $x_k \in \hat K_X$. Ta gặp mâu thuẫn.
:::

Vậy các đa tạp Stein chính là các đa tạp phức mà trên đó Định lý B đúng. Với một tập mở $\Omega \subseteq \mathbb{C}^n$, đây là thêm một tính chất tương đương với các tính chất của @thm:dhol-cartan-thullen.

::: check chk:stei-consequences
1. Thác triển hàm $z^2 + z^{-3}$ từ $\{zw = 1\}$ lên $\mathbb{C}^2$ theo hai cách, và viết hiệu dưới dạng một bội của $zw - 1$.
2. Cho $X = \mathbb{C}^2$, $f_1 = z$ và $f_2 = 1 - zw$. Tìm $a_1$ và $a_2$ với $a_1f_1 + a_2f_2 = 1$.
3. Theo @cor:stei-topology, $\mathbb{C}^2 \setminus \{0\}$ có thể là đa tạp Stein không? Đa tạp này tương đương đồng luân với mặt cầu $S^3$. Dùng việc $H^3(S^3, \mathbb{C}) \cong \mathbb{C}$.
:::
