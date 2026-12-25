---
title: "Công thức Mackey"
source: content/A8-representations-of-finite-groups/06-mackey-theory/02-mck-formula.md
source_hash: "13d5978e"
translator: agent
reviewed_by: ""
---

Luật thuận nghịch Frobenius biến chuẩn của một đặc trưng cảm sinh thành $\langle \psi, \operatorname{Res}\operatorname{Ind}\psi \rangle_H$. Vậy ta cần thu hẹp của một đặc trưng cảm sinh về một nhóm con. Mục này tính $\operatorname{Res}_K \operatorname{Ind}_H \psi$ với hai nhóm con bất kỳ $H$ và $K$, mỗi lớp kép $KsH$ cho một số hạng.

## Biểu diễn liên hợp

Một phần tử $s \in G$ chuyển $H$ thành nhóm con $sHs^{-1}$, và nó chuyển theo các biểu diễn của $H$.

::: definition def:mck-conjugate (Biểu diễn liên hợp)
Cho $\sigma: H \to \mathrm{GL}(W)$ là một biểu diễn, và cho $s \in G$. **Biểu diễn liên hợp** ${}^s\sigma$ là biểu diễn của $sHs^{-1}$ trên cùng không gian $W$ cho bởi
$$ {}^s\sigma(x) = \sigma(s^{-1}xs) \qquad (x \in sHs^{-1}). $$
Ta viết ${}^sW$ cho $W$ với tác động này. Với một hàm lớp $\psi$ trên $H$, liên hợp ${}^s\psi$ là hàm lớp $x \mapsto \psi(s^{-1}xs)$ trên $sHs^{-1}$.
:::

::: lean def:mck-conjugate
:::

Ánh xạ $x \mapsto s^{-1}xs$ là một đẳng cấu từ $sHs^{-1}$ lên $H$, và ${}^s\sigma$ là hợp của $\sigma$ với ánh xạ này. Vậy ${}^sW$ bất khả quy đúng khi $W$ bất khả quy, và ${}^s\psi$ là đặc trưng của ${}^sW$. Quy tắc ${}^{st}\psi = {}^s({}^t\psi)$ đúng, vì $(st)^{-1}x(st) = t^{-1}(s^{-1}xs)t$. Với $h \in H$, ${}^h\psi = \psi$, vì $\psi$ là một hàm lớp. Khi $H$ chuẩn tắc, $sHs^{-1} = H$, nên ${}^s\psi$ lại là một hàm lớp trên $H$, và $G$ tác động lên các đặc trưng của $H$.

## Công thức

Cho $S$ là một hệ đại diện của các lớp kép $K \backslash G / H$. Với $s \in S$, đặt
$$ K_s = K \cap sHs^{-1}, $$
một nhóm con của $K$. Liên hợp ${}^s\psi$ được xác định trên $sHs^{-1}$, nên nó thu hẹp được về $K_s$. @fig:mck-formula vẽ các nhóm có liên quan.

::: figure fig:mck-formula {fig=a8-mck-formula width=0.85}
Các nhóm con trong công thức Mackey. Nhóm $K_s = K \cap sHs^{-1}$ nằm trong $K$ và trong liên hợp $sHs^{-1}$ của $H$. Đường đi của công thức đi từ $H$ tới $sHs^{-1}$ bằng phép liên hợp bởi $s$, rồi xuống $K_s$ bằng phép thu hẹp, và lên $K$ bằng phép cảm sinh.
:::

::: theorem thm:mck-formula (Công thức Mackey) {lean="none: chứng minh cần việc phân tích một biểu diễn cảm sinh rồi hạn chế theo các lớp kép, điều mà Mathlib chưa có, và được để lại cho một lượt sau"}
Cho $W$ là một biểu diễn của $H$ với đặc trưng $\psi$. Khi đó
$$ \operatorname{Res}^G_K\operatorname{Ind}_H^G W \cong \bigoplus_{s \in S}\operatorname{Ind}_{K_s}^K\operatorname{Res}^{sHs^{-1}}_{K_s}{}^sW. $$
Với mỗi hàm lớp $\psi$ trên $H$,
$$ \operatorname{Res}^G_K\operatorname{Ind}_H^G\psi = \sum_{s \in S}\operatorname{Ind}_{K_s}^K\operatorname{Res}_{K_s}{}^s\psi. $$
:::

Vế phải không phụ thuộc vào cách chọn $S$, vì vế trái không phụ thuộc. Ta gọi đây là **công thức Mackey**. Ta chứng minh nó hai lần: một lần cho hàm lớp, bằng công thức của Frobenius, và một lần cho môđun.

::: proof
Trước hết ta viết hàm lớp cảm sinh thành một tổng chạy trên các lớp kề. Trong @def:indr-induced-character, các số hạng ứng với $x$ và $xh$ với $h \in H$ bằng nhau, vì $\psi$ là một hàm lớp trên $H$. Vậy
$$ \operatorname{Ind}_H^G\psi(g) = \sum_{xH \in G/H,\ gxH = xH}\psi(x^{-1}gx), \qquad (\ast) $$
vì $gxH = xH$ đúng khi $x^{-1}gx \in H$.

Cho $k \in K$. Các lớp kề $xH$ trong $G/H$ chia vào các lớp kép $KsH$, nên tổng $(\ast)$ tách thành một phần cho mỗi $s \in S$. Các lớp kề nằm trong $KsH$ là các lớp kề $k'sH$ với $k' \in K$. Hai lớp kề như vậy bằng nhau, $k'sH = k''sH$, đúng khi $k''^{-1}k' \in sHs^{-1}$, tức là khi $k''^{-1}k' \in K_s$. Vậy $k'K_s \mapsto k'sH$ là một song ánh từ $K/K_s$ lên các lớp kề nằm trong $KsH$.

Với $x = k's$, điều kiện $gxH = xH$ với $g = k$ nói rằng $s^{-1}k'^{-1}kk's \in H$. Vì $k'^{-1}kk' \in K$, điều này có nghĩa là $k'^{-1}kk' \in K_s$. Khi đó số hạng là $\psi(s^{-1}(k'^{-1}kk')s) = {}^s\psi(k'^{-1}kk')$. Vậy phần của $(\ast)$ ứng với $s$ là
$$ \sum_{k'K_s \in K/K_s,\ k'^{-1}kk' \in K_s}{}^s\psi(k'^{-1}kk'), $$
và theo $(\ast)$ cho $K_s \le K$, đây là $\operatorname{Ind}_{K_s}^K\operatorname{Res}_{K_s}{}^s\psi(k)$. Lấy tổng trên $s \in S$ ta được công thức cho hàm lớp.
:::

::: proof
Bây giờ đến môđun. Theo A6, @def:hadj-induced-module, $V = \operatorname{Ind}_H^G W = \bigoplus_{xH \in G/H} x \otimes W$, và $g(x \otimes w) = gx \otimes w$. Với $s \in S$, cho $V_s$ là tổng của các không gian $x \otimes W$ với $xH \subseteq KsH$. Khi đó $V = \bigoplus_{s \in S}V_s$. Một phần tử $k \in K$ ánh xạ $x \otimes W$ lên $kx \otimes W$, và $kxH \subseteq KsH$. Vậy mỗi $V_s$ là một $K$-môđun con, và $\operatorname{Res}_K V = \bigoplus_s V_s$.

Cố định $s$, và cho $W_s = s \otimes W \subseteq V_s$. Với $k \in K_s$, viết $k = shs^{-1}$ với $h \in H$. Khi đó
$$ k(s \otimes w) = sh \otimes w = s \otimes hw = s \otimes \sigma(s^{-1}ks)w. $$
Vậy $W_s$ là một $K_s$-môđun con, và $w \mapsto s \otimes w$ là một đẳng cấu từ $\operatorname{Res}_{K_s}{}^sW$ lên $W_s$. Ánh xạ
$$ \Phi: \mathbb{C}[K] \otimes_{\mathbb{C}[K_s]} W_s \to V_s, \qquad k \otimes u \mapsto ku, $$
xác định tốt và $K$-tuyến tính, vì $kk_0 \otimes u$ và $k \otimes k_0u$ có cùng ảnh với $k_0 \in K_s$. Ảnh của nó chứa $k's \otimes W$ với mỗi $k' \in K$, nên $\Phi$ là toàn ánh. Cả hai vế có cùng số chiều $[K : K_s]\dim W$, theo cách đếm lớp kề ở trên. Vậy $\Phi$ là một đẳng cấu, và $V_s \cong \operatorname{Ind}_{K_s}^K\operatorname{Res}_{K_s}{}^sW$.
:::

Chứng minh thứ nhất không cần môđun. Chứng minh thứ hai cho thấy nhiều hơn: nó tìm ra các hạng tử bên trong $\operatorname{Ind}W$, mỗi lớp kép một khối $V_s$.

## Số đan xen

Luật thuận nghịch biến công thức này thành một công thức cho các tích trong.

::: corollary cor:mck-intertwining (Số đan xen) {lean="none: chứng minh cần việc phân tích một biểu diễn cảm sinh rồi hạn chế theo các lớp kép, điều mà Mathlib chưa có, và được để lại cho một lượt sau"}
Cho $\psi$ là một hàm lớp trên $H$ và $\varphi$ là một hàm lớp trên $K$. Khi đó
$$ \langle \operatorname{Ind}_H^G\psi, \operatorname{Ind}_K^G\varphi \rangle_G = \sum_{s \in S}\langle \operatorname{Res}_{K_s}{}^s\psi, \operatorname{Res}_{K_s}\varphi \rangle_{K_s}. $$
:::

::: proof
Theo @thm:indr-frobenius-reciprocity cho $K$, vế trái là $\langle \operatorname{Res}_K\operatorname{Ind}_H\psi, \varphi \rangle_K$. Khai triển nó bằng @thm:mck-formula, và áp dụng luật thuận nghịch cho $K_s \le K$ vào từng số hạng.
:::

Với $\psi = 1$ và $\varphi = 1$, mỗi số hạng bằng $1$. Vậy $\langle \operatorname{Ind}_H^G 1, \operatorname{Ind}_K^G 1 \rangle = |K \backslash G/H|$, số các lớp kép. Với $H = K$, đây là hạng của $G$ trên $G/H$ từ Chương 5.

## Lại nhóm con Young

Lấy $G = S_4$ và $H = K = Y = \langle (1\ 2), (3\ 4) \rangle$, với các phần tử đại diện $1$, $(2\ 3)$ và $(1\ 3)(2\ 4)$ của Mục 6.1. Phần tử $(1\ 3)(2\ 4)$ chuẩn hóa $Y$, nên $K_s = Y$ với $s = 1$ và với $s = (1\ 3)(2\ 4)$. Với $s = (2\ 3)$, $K_s = 1$. Với $\psi = 1$, công thức cho
$$ \operatorname{Res}_Y\operatorname{Ind}_Y^{S_4}1 = 1 + \operatorname{Ind}_1^Y 1 + 1 = 1 + \chi_{\mathrm{reg}} + 1, $$
có bậc $1 + 4 + 1 = 6$. Các giá trị của nó tại $1$, $(1\ 2)$, $(3\ 4)$ và $(1\ 2)(3\ 4)$ là $6, 2, 2, 2$.

Các lớp kề trái của $Y$ là $6$ cặp $\{i, j\}$, nên $\pi = \operatorname{Ind}_Y^{S_4}1$ là đặc trưng hoán vị trên các cặp. Trên các lớp của $1$, $(1\ 2)$, $(1\ 2)(3\ 4)$, $(1\ 2\ 3)$ và $(1\ 2\ 3\ 4)$, nó là $\pi = 6, 2, 2, 0, 0$. Thu hẹp của nó về $Y$ khớp với công thức. Theo @cor:mck-intertwining, $\langle \pi, \pi \rangle = 3$, và thật vậy $\pi = 1 + \chi_2 + \chi_3$ theo ký hiệu của Chương 5. Phép kiểm thử của gói `examples/A8/mackey` kiểm tra công thức trên $S_4$ cho cả hai nhóm con Young $S_2 \times S_2$ và $S_3 \times S_1$, với đặc trưng tầm thường và đặc trưng dấu.

::: check chk:mck-formula
1. Cho $H = 1$. Công thức Mackey nói gì về $\operatorname{Res}_K\chi_{\mathrm{reg}}$?
2. Cho $K = H$ chuẩn tắc trong $G$. Chứng minh rằng $\operatorname{Res}_H\operatorname{Ind}_H\psi = \sum_{s \in G/H}{}^s\psi$.
3. Dùng @cor:mck-intertwining để tính $\langle \operatorname{Ind}_Y^{S_4}1, \operatorname{Ind}_{S_3}^{S_4}1 \rangle$, trong đó $S_3$ giữ cố định điểm $4$.
:::
