---
title: "Các không gian đối xứng"
source: content/G12-lie-groups/11-noncompact-groups/10-ncss-link-g8.md
source_hash: "f59daadb"
translator: agent
reviewed_by: ""
---

Mục này nối chương với các không gian đối xứng của G8. Cho $\mathfrak{g}$ không có iđêan đơn compact nào. Nhóm con của một iđêan compact cố định mỗi điểm của $G/K$, nên ta không mất gì.

## Không gian $G/K$ {#sec:ncss-link-g8-space link=G8}

Theo @thm:ncss-cartan, $G/K = \operatorname{Ad}(G)/K_1$ với nhóm compact $K_1 = \operatorname{Ad}(K)$, kể cả khi $K$ không compact. Vậy $(\operatorname{Ad}(G), K_1)$ là một cặp đối xứng (@def:rsym-pair). Các $U \in \mathfrak{k}$ có $[U, \mathfrak{p}] = 0$ tạo thành một iđêan của $\mathfrak{g}$ nằm bên trong $\mathfrak{k}$. Đó là một iđêan compact, nên $U = 0$, và cặp này là hữu hiệu. Ta đồng nhất $\mathfrak{p}$ với không gian tiếp xúc tại $o = eK$. Dạng Killing là một tích vô hướng trên $\mathfrak{p}$ mà $K$ bảo toàn, nên nó cho một metric trên $G/K$ mà $G$ bảo toàn, và $G/K$ là một không gian đối xứng (@thm:rsym-pair).

Với $X, Y \in \mathfrak{p}$ trực chuẩn, cho $\operatorname{sec}(X, Y)$ là độ cong thiết diện của mặt phẳng của chúng, mà G8 viết là $K(X, Y)$. Theo @thm:rsym-curvature và tính bất biến của $\kappa$
$$ \operatorname{sec}(X, Y) = -\kappa([[X, Y], Y], X) = \kappa([X, Y], [X, Y]) \le 0 . $$ {#eq:ncss-curvature}
Dấu này đúng vì $[X, Y] \in \mathfrak{k}$, và $\kappa$ âm ở đó. Với $SL(2, \mathbb{R})$, lấy $X = \operatorname{diag}(1, -1)/\sqrt8$ và $Y = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}/\sqrt8$. Khi đó $[X, Y] = \frac14\begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$, và @eq:ncss-kappa-sl2 cho độ cong $-\frac12$. Vậy $G/K$ là nửa mặt phẳng với một tỉ lệ khác: $\kappa$ bằng hai lần metric thông thường.

Theo @eq:rsym-ricci, độ cong Ricci là $-\frac12\kappa$ trên $\mathfrak{p}$, và nó xác định âm. Vậy $G/K$ thuộc kiểu không compact (@def:rsym-types), và ta áp dụng được @thm:rsym-types. Các đường trắc địa đi qua $o$ là $\exp(tX)o$ với $X \in \mathfrak{p}$. Vậy vi phôi $\mathfrak{p} \to G/K$ của phân tích Cartan là ánh xạ mũ của hình học Riemann. Các đường cong $p_t$ trong chứng minh của @thm:ncss-maximal-compact là các đường trắc địa.

## Các không gian con phẳng và tọa độ cực {#sec:ncss-link-g8-flats link=G8}

Tập $\exp(\mathfrak{a})o$ là một không gian con phẳng, tức là một bản sao của một không gian Euclid, và hạng thực là hạng của không gian đối xứng (@lem:rsym-flats, @def:rsym-rank). Theo @cor:ncss-kak, mỗi điểm là $k\exp(H)o$ với đúng một $H \in \overline{\mathfrak{a}^+}$. Khoảng cách từ nó đến $o$ là $\kappa(H, H)^{1/2}$. Mật độ $\prod\sinh(\alpha(H))^{m_\alpha}$ của @thm:ncss-haar là diện tích của quỹ đạo của $K$ đi qua điểm này, sai khác một hằng số.

## Trở lại các nhóm con compact {#sec:ncss-link-g8-compact link=G8}

Để có một chứng minh thứ hai của @thm:ncss-maximal-compact, cho một nhóm con compact $C$ tác động trên đa tạp Hadamard $G/K$. Các quỹ đạo của nó bị chặn. Theo @thm:chad-cartan-fixed-point, nó có một điểm bất động $go$, và $g^{-1}Cg \subseteq K$. G8 lấy tâm của quả cầu nhỏ nhất bao quanh một quỹ đạo. Cartan dùng một tâm khác [@bridson1999]: điểm $x$ mà tại đó trung bình của $d(x, co)^2$ theo $c \in C$ là nhỏ nhất. Mục 11.3 dùng tổng @eq:ncss-convex của các hàm mũ thay cho bình phương khoảng cách. Cả ba chứng minh dùng một hàm lồi có đúng một điểm cực tiểu.

Ba mặt phẳng có độ cong hằng là các trường hợp đơn giản nhất. Mặt cầu $SU(2)/U(1)$ là đối ngẫu của $\mathbb{H}^2 = SL(2, \mathbb{R})/SO(2)$: đại số của nó là $\mathfrak{k} \oplus i\mathfrak{p}$, và dấu của độ cong thay đổi (@prop:rsym-dual). Mặt phẳng Euclid là thương của nhóm các phép dời hình của nó theo các phép quay. Ở đó $[\mathfrak{p}, \mathfrak{p}] = 0$, nên độ cong là $0$, và nhóm này không nửa đơn.

::: check chk:ncss-link-g8
1. Với những $X, Y \in \mathfrak{p}$ nào thì độ cong @eq:ncss-curvature bằng $0$?
2. Số chiều lớn nhất của một không gian con phẳng trong $SL(n, \mathbb{R})/SO(n)$ là bao nhiêu?
3. Độ cong của $SL(3, \mathbb{R})/SO(3)$ có một cận trên âm không?
:::
