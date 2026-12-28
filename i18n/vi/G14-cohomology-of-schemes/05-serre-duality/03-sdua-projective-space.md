---
title: "Đối ngẫu trên không gian xạ ảnh"
source: content/G14-cohomology-of-schemes/05-serre-duality/03-sdua-projective-space.md
source_hash: "cc81fc0a"
translator: agent
reviewed_by: ""
---

## Một lớp làm dịch chuyển đối đồng điều

Giả sử $\alpha \in \operatorname{Ext}^1(\mathcal{F}, \mathcal{G})$ ứng với một mở rộng $0 \to \mathcal{G} \to \mathcal{E} \to \mathcal{F} \to 0$. Các cấu xạ nối $H^j(\mathcal{F}) \to H^{j+1}(\mathcal{G})$ nâng bậc thêm $1$. Tương tự, một lớp bậc $i$ nâng bậc thêm $i$. Ta định nghĩa ánh xạ này cho mọi $i$ cùng một lúc.

Cho $X$ là một không gian vành, $\mathcal{F}$ và $\mathcal{G}$ là hai $\mathcal{O}_X$-môđun, $\varepsilon : \mathcal{F} \to \mathcal{I}^\bullet$ và $\mathcal{G} \to \mathcal{J}^\bullet$ là các giải thức nội xạ, và $\alpha \in \operatorname{Ext}^i_X(\mathcal{F}, \mathcal{G})$. Lớp $\alpha$ được cho bởi một cấu xạ $a : \mathcal{F} \to \mathcal{J}^i$ với $da = 0$. Theo @thm:resl-comparison có các cấu xạ $a^j : \mathcal{I}^j \to \mathcal{J}^{i+j}$ với $a^0\varepsilon = a$ và $da^j = a^{j+1}d$, và hai cách chọn bất kỳ là đồng luân với nhau. Khi thay đổi $a$ một lượng $d \circ b$ với $b : \mathcal{F} \to \mathcal{J}^{i-1}$, ta cũng được các cấu xạ đồng luân. Vậy $\alpha$ cho ta một ánh xạ được xác định tốt
$$ \alpha_\ast : H^j(X, \mathcal{F}) \to H^{i+j}(X, \mathcal{G}) , \qquad [s] \mapsto [a^j(s)] \quad \text{với } s \in \Gamma(X, \mathcal{I}^j) , \ ds = 0 . $$ {#eq:sdua-action}
Ánh xạ này cộng tính theo $\alpha$. Với $i = 0$, đó là ánh xạ thông thường. Với $\varphi : \mathcal{F}' \to \mathcal{F}$ ta có $(\varphi^\ast\alpha)_\ast = \alpha_\ast \circ \varphi_\ast$. Với các cấu xạ nối, nó tương thích sai khác một dấu.

::: lemma lem:sdua-product (Các cấu xạ nối và các tích) {lean="none: không có trong Mathlib cho các bó môđun ở phiên bản được cố định"}
Cho $0 \to \mathcal{K} \to \mathcal{E} \to \mathcal{F} \to 0$ là một dãy khớp các $\mathcal{O}_X$-môđun. Cho $\alpha \in \operatorname{Ext}^i_X(\mathcal{K}, \mathcal{G})$ và $\beta \in H^j(X, \mathcal{F})$, với các ảnh qua cấu xạ nối $\partial\alpha \in \operatorname{Ext}^{i+1}_X(\mathcal{F}, \mathcal{G})$ và $\delta\beta \in H^{j+1}(X, \mathcal{K})$. Khi đó $(\partial\alpha)_\ast(\beta) = (-1)^{j+1}\alpha_\ast(\delta\beta)$ trong $H^{i+j+1}(X, \mathcal{G})$.
:::

::: proof
Theo phần 2 của @thm:resl-horseshoe có các giải thức nội xạ sao cho $0 \to \mathcal{I}_K^\bullet \to \mathcal{I}_E^\bullet \to \mathcal{I}_F^\bullet \to 0$ là khớp và $\mathcal{I}_E^j = \mathcal{I}_K^j \oplus \mathcal{I}_F^j$ ở mỗi bậc. Giả sử các cấu xạ $a^j : \mathcal{I}_K^j \to \mathcal{J}^{i+j}$ ứng với $\alpha$. Gọi $\tilde a^j : \mathcal{I}_E^j \to \mathcal{J}^{i+j}$ là cấu xạ bằng $a^j$ trên hạng tử thứ nhất và bằng $0$ trên hạng tử thứ hai. Khi đó $c^j = d\tilde a^j - \tilde a^{j+1}d$ bằng $0$ trên $\mathcal{I}_K^j$, nên nó là một cấu xạ $\mathcal{I}_F^j \to \mathcal{J}^{i+j+1}$, và $c^{j+1}d = d\tilde a^{j+1}d = -dc^j$. Vậy các cấu xạ $(-1)^jc^j$ giao hoán với $d$.

Thu hẹp của $\tilde a^0$ lên $\mathcal{E}$ thác triển $a$, và ảnh của nó qua $d$ là $c^0$, thu hẹp lên $\mathcal{F}$. Vậy $\partial\alpha$ được cho bởi $c^0|_{\mathcal{F}}$, và $(\partial\alpha)_\ast$ được cho bởi $(-1)^jc^j$. Cho $s \in \Gamma(X, \mathcal{I}_F^j)$ là một đối chu trình đại diện cho $\beta$, và nâng $s$ lên thành $(0, s) \in \Gamma(X, \mathcal{I}_E^j)$. Khi đó $\delta\beta$ là lớp của $d(0, s) \in \Gamma(X, \mathcal{I}_K^{j+1})$, và
$$ (-1)^jc^j(s) = (-1)^j\bigl(d\tilde a^j(0, s) - \tilde a^{j+1}d(0, s)\bigr) = (-1)^{j+1}a^{j+1}(d(0, s)) . \qquad \square $$
:::

## Định lý

Cho $k$ là một trường, $P = \mathbb{P}^n_k$ và $\omega = \omega_P \cong \mathcal{O}(-n-1)$. Theo @prop:cpsp-trace có một đẳng cấu chính tắc $t : H^n(P, \omega) \to k$, gọi là vết. Với $n = 0$, đó là ánh xạ đồng nhất của $k$. Ta viết $V^\vee$ cho đối ngẫu của một không gian vectơ $V$ trên $k$.

::: theorem thm:sdua-projective-space (Đối ngẫu trên không gian xạ ảnh) {lean="none: không có trong Mathlib ở phiên bản được cố định"}
Cho $k$ là một trường, $n \geq 0$, $P = \mathbb{P}^n_k$, và cho $\mathcal{F}$ là một bó mạch lạc trên $P$.

1. Với $0 \leq i \leq n$, phép ghép cặp
$$ \operatorname{Ext}^i_P(\mathcal{F}, \omega) \times H^{n-i}(P, \mathcal{F}) \to k , \qquad (\alpha, \beta) \mapsto t(\alpha_\ast(\beta)) $$ {#eq:sdua-projective-space}
là một phép ghép cặp hoàn hảo giữa các không gian vectơ hữu hạn chiều.

2. Với $i > n$ ta có $\operatorname{Ext}^i_P(\mathcal{F}, \omega) = 0$.
:::

::: proof
Phép ghép cặp cho ta các ánh xạ tuyến tính $D^i_{\mathcal{F}} : \operatorname{Ext}^i_P(\mathcal{F}, \omega) \to H^{n-i}(P, \mathcal{F})^\vee$, tự nhiên theo $\mathcal{F}$. Các không gian $H^{n-i}(P, \mathcal{F})$ hữu hạn chiều theo @thm:sfin-serre. Vậy để chứng minh phần 1, ta chỉ ra rằng $D^i_{\mathcal{F}}$ là song ánh. Nếu $n = 0$ thì $\mathcal{F}$ là một không gian vectơ hữu hạn chiều, và cả hai phần đều suy ra từ các định nghĩa. Giả sử $n \geq 1$.

*Trường hợp $i = 0$.* Với $\mathcal{F} = \mathcal{O}(m)$, phép ghép cặp là $H^0(\omega(-m)) \times H^n(\mathcal{O}(m)) \to k$, và nó hoàn hảo theo @thm:cpsp-pairing. Vậy $D^0$ là song ánh với các tổng hữu hạn của các bó $\mathcal{O}(m)$. Theo @cor:qcoh-graded-presentation, mỗi $\mathcal{F}$ có một biểu diễn $\mathcal{E}_1 \to \mathcal{E}_0 \to \mathcal{F} \to 0$ bằng các tổng như vậy. Hàm tử $\operatorname{Hom}(-, \omega)$ khớp trái. Hàm tử $H^n(P, -)$ khớp phải trên các bó mạch lạc, vì $H^{n+1}$ bằng $0$ theo @cor:cech-bound. Vậy $H^n(P, -)^\vee$ cũng khớp trái. Áp dụng bổ đề năm (@thm:chcx-five) cho hai hàng
$$ \begin{array}{ccccccc} 0 & \to & \operatorname{Hom}(\mathcal{F}, \omega) & \to & \operatorname{Hom}(\mathcal{E}_0, \omega) & \to & \operatorname{Hom}(\mathcal{E}_1, \omega) \\ 0 & \to & H^n(\mathcal{F})^\vee & \to & H^n(\mathcal{E}_0)^\vee & \to & H^n(\mathcal{E}_1)^\vee \end{array} $$
với các ánh xạ dọc $D^0$, ta thấy $D^0_{\mathcal{F}}$ là song ánh.

*Bước chuyển sang $i \geq 1$.* Theo @thm:qcoh-serre có một toàn cấu $\mathcal{E} = \mathcal{O}(-m)^r \to \mathcal{F}$ với $m \geq 1$. Gọi $\mathcal{K}$ là hạt nhân của nó. Với $i \geq 1$ ta có $\operatorname{Ext}^i(\mathcal{E}, \omega) = H^i(\omega(m))^r = 0$ theo @thm:cpsp-cohomology và @cor:cech-bound. Với $1 \leq i \leq n$ ta cũng có $H^{n-i}(\mathcal{E}) = 0$, vì $n - i < n$ và $-m < 0$. Vậy các hàng của biểu đồ
$$ \begin{array}{ccccccc} \operatorname{Ext}^{i-1}(\mathcal{E}, \omega) & \to & \operatorname{Ext}^{i-1}(\mathcal{K}, \omega) & \to & \operatorname{Ext}^i(\mathcal{F}, \omega) & \to & 0 \\ H^{n-i+1}(\mathcal{E})^\vee & \to & H^{n-i+1}(\mathcal{K})^\vee & \to & H^{n-i}(\mathcal{F})^\vee & \to & 0 \end{array} $$
là khớp với $1 \leq i \leq n$. Các ánh xạ dọc là $D^{i-1}_{\mathcal{E}}$, $D^{i-1}_{\mathcal{K}}$ và $D^i_{\mathcal{F}}$. Hình vuông bên trái giao hoán, còn hình vuông bên phải giao hoán sai khác một dấu theo @lem:sdua-product. Nếu $D^{i-1}$ là song ánh với mọi bó mạch lạc thì $D^i_{\mathcal{F}}$ là song ánh. Bằng quy nạp, điều này chứng minh phần 1.

*Các bậc $i > n$.* Hàng trên là khớp với mọi $i \geq 1$. Với $i = n + 1$, nhóm $\operatorname{Ext}^n(\mathcal{K}, \omega)$ đối ngẫu với $H^0(\mathcal{K}) \subseteq H^0(\mathcal{E}) = 0$, nên $\operatorname{Ext}^{n+1}(\mathcal{F}, \omega) = 0$ với mọi bó mạch lạc $\mathcal{F}$. Với $i > n + 1$, hàng này cho ta $\operatorname{Ext}^i(\mathcal{F}, \omega) \cong \operatorname{Ext}^{i-1}(\mathcal{K}, \omega)$, và nhóm sau bằng $0$ theo quy nạp. $\square$
:::

Với $\mathcal{F}$ tự do địa phương, định lý nói rằng $H^i(P, \mathcal{F}^\vee \otimes \omega)$ và $H^{n-i}(P, \mathcal{F})$ đối ngẫu với nhau, và với $\mathcal{F} = \mathcal{O}(m)$ ta gặp lại @cor:cpsp-duality. Điều ta thu được thêm là $\mathcal{F}$ có thể là bó cấu trúc của một lược đồ con.

::: example ex:sdua-quartic-again (Trở lại bảng của đường cong bậc bốn)
Cho $C \subset P = \mathbb{P}^2_k$ là lược đồ không điểm của một dạng $f$ bậc $d \geq 1$. Giải thức $0 \to \mathcal{O}(-d) \xrightarrow{f} \mathcal{O} \to \mathcal{O}_C \to 0$ và phần 4 của @prop:sdua-ext-rules cho ta
$$ \mathcal{E}xt^1(\mathcal{O}_C, \omega) = \mathcal{O}_C(d - 3) , \qquad \mathcal{E}xt^i(\mathcal{O}_C, \omega) = 0 \text{ với } i \neq 1 . $$
Vậy dãy phổ chỉ có một hàng, và $\operatorname{Ext}^{1+p}_P(\mathcal{O}_C(m), \omega) = H^p(C, \mathcal{O}_C(d - 3 - m))$. Theo @thm:sdua-projective-space, không gian này đối ngẫu với $H^{1-p}(C, \mathcal{O}_C(m))$. Với $d = 4$ và $p = 0$, đó là @eq:sdua-quartic, lần này có một phép ghép cặp đứng sau các con số.
:::

Ví dụ này cho thấy cách chuyển sang một lược đồ con $X$ có đối chiều $r$. Bó $\mathcal{E}xt^r(\mathcal{O}_X, \omega_P)$ thay thế cho $\omega$. Nếu các bó $\operatorname{Ext}$ khác triệt tiêu, như xảy ra ở đây, thì tính đối ngẫu của $P$ chuyển sang $X$ ở mọi bậc.

::: check chk:sdua-projective-space

1. Cho $Z \subset \mathbb{P}^n_k$ là một tập hữu hạn gồm $s$ điểm hữu tỉ. Tìm số chiều của $\operatorname{Ext}^i(\mathcal{O}_Z(m), \omega)$ với mọi $i$ và $m$ từ định lý, rồi tìm lại một lần nữa từ @prop:sdua-ext-affine khi $n = 2$.
2. Chứng minh của bước chuyển sang $i \geq 1$ hỏng ở chỗ nào nếu ta lấy $m = 0$?
3. Cho $L \subset \mathbb{P}^3_k$ là một đường thẳng. Bó nào trong các bó $\mathcal{E}xt^i(\mathcal{O}_L, \omega)$ khác $0$? Hãy dùng phức Koszul, và tìm bó đó.
:::
