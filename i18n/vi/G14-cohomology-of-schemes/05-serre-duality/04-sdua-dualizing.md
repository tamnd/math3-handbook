---
title: "Bó đối ngẫu hóa"
source: content/G14-cohomology-of-schemes/05-serre-duality/04-sdua-dualizing.md
source_hash: "92fe40b0"
translator: agent
reviewed_by: ""
---

## Điều ta cần tìm

Trong mục này, $X$ là một lược đồ xạ ảnh trên một trường $k$, tức là một lược đồ con đóng của một $\mathbb{P}^N_k$ nào đó. Ta chỉ đòi hỏi tính đối ngẫu ở bậc cao nhất.

::: definition def:sdua-dualizing (Bó đối ngẫu hóa) {lean="none: không có trong Mathlib ở phiên bản được cố định"}
Cho $X$ là một lược đồ xạ ảnh khác rỗng có số chiều $n$ trên một trường $k$. Một **bó đối ngẫu hóa** (dualizing sheaf) của $X$ là một bó mạch lạc $\omega^\circ_X$ trên $X$ cùng với một ánh xạ tuyến tính $\operatorname{tr} : H^n(X, \omega^\circ_X) \to k$, gọi là *vết*, sao cho với mỗi bó mạch lạc $\mathcal{F}$ trên $X$, phép ghép cặp
$$ \operatorname{Hom}_X(\mathcal{F}, \omega^\circ_X) \times H^n(X, \mathcal{F}) \to k , \qquad (\varphi, \beta) \mapsto \operatorname{tr}(\varphi_\ast(\beta)) $$ {#eq:sdua-dualizing}
là một phép ghép cặp hoàn hảo giữa các không gian vectơ hữu hạn chiều.
:::

Theo @thm:sdua-projective-space, bó $\omega_P$ cùng với ánh xạ $t$ là một bó đối ngẫu hóa của $P = \mathbb{P}^n_k$.

Có nhiều nhất một bó đối ngẫu hóa, theo một nghĩa mạnh. Cho $(\omega, \operatorname{tr})$ và $(\omega', \operatorname{tr}')$ là hai bó như vậy. Dạng tuyến tính $\operatorname{tr}$ trên $H^n(X, \omega)$ ứng với đúng một cấu xạ $\varphi : \omega \to \omega'$, thỏa mãn $\operatorname{tr}'(\varphi_\ast(\beta)) = \operatorname{tr}(\beta)$ với mọi $\beta$. Tương tự, có đúng một $\psi : \omega' \to \omega$ với $\operatorname{tr} \circ \psi_\ast = \operatorname{tr}'$. Khi đó $\operatorname{tr} \circ (\psi\varphi)_\ast = \operatorname{tr}$, và cấu xạ đồng nhất cũng có tính chất này, nên $\psi\varphi = \operatorname{id}$. Tương tự, $\varphi\psi = \operatorname{id}$. Vậy có một đẳng cấu $\omega \to \omega'$ duy nhất tương thích với các vết. Nói riêng, $\omega^\circ_X$ không phụ thuộc vào phép nhúng của $X$.

## Sự tồn tại

@ex:sdua-quartic-again cho ta biết phải tìm ở đâu: đó là bó $\mathcal{E}xt^r(\mathcal{O}_X, \omega_P)$, trong đó $r$ là đối chiều. Trước hết ta chỉ ra rằng đây là bó $\operatorname{Ext}$ có bậc thấp nhất có thể khác $0$.

::: lemma lem:sdua-low-ext (Các bó Ext bậc thấp triệt tiêu) {lean="none: không có trong Mathlib ở phiên bản được cố định"}
Cho $k$ là một trường, $P = \mathbb{P}^N_k$, và cho $\mathcal{F}$ là một bó mạch lạc trên $P$ mà giá có số chiều không quá $n$. Khi đó $\mathcal{E}xt^i(\mathcal{F}, \omega_P) = 0$ với mọi $i < N - n$.
:::

::: proof
Cho $i < N - n$. Với mỗi $m$, không gian $\operatorname{Ext}^i_P(\mathcal{F}(-m), \omega_P)$ đối ngẫu với $H^{N-i}(P, \mathcal{F}(-m))$ theo @thm:sdua-projective-space. Bó $\mathcal{F}(-m)$ là ảnh trực tiếp của một bó trên giá của nó, và giá này là một không gian Noether có số chiều không quá $n < N - i$. Vậy đối đồng điều của nó ở bậc $N - i$ bằng $0$ theo @prop:drvf-closed và @thm:shfc-vanishing. Với $m$ lớn, @prop:sdua-ext-twist cho ta $H^0(P, \mathcal{E}xt^i(\mathcal{F}, \omega_P)(m)) = 0$. Với $m$ lớn, bó mạch lạc $\mathcal{E}xt^i(\mathcal{F}, \omega_P)(m)$ còn sinh bởi các lát cắt toàn cục của nó, theo @thm:qcoh-serre. Vậy bó này bằng $0$. $\square$
:::

::: theorem thm:sdua-dualizing (Sự tồn tại của bó đối ngẫu hóa) {lean="none: không có trong Mathlib ở phiên bản được cố định"}
Cho $k$ là một trường, và cho $X$ là một lược đồ con đóng khác rỗng của $P = \mathbb{P}^N_k$ có số chiều $n$. Đặt $r = N - n$. Khi đó
$$ \omega^\circ_X = \mathcal{E}xt^r_P(\mathcal{O}_X, \omega_P) $$ {#eq:sdua-omega}
là một bó mạch lạc trên $X$. Cùng với một ánh xạ vết thích hợp, nó là một bó đối ngẫu hóa của $X$.
:::

::: proof
Kế hoạch gồm bốn dòng.

- Lấy một giải thức nội xạ của $\omega_P$, và trong đó lấy các lát cắt bị iđêan của $X$ triệt tiêu. Cách làm này cho ta một phức $\mathcal{K}^\bullet$ gồm các $\mathcal{O}_X$-môđun nội xạ.
- Theo bổ đề, phức này khớp ở dưới bậc $r$, và phần đó tách ra làm hạng tử trực tiếp.
- Vậy $\operatorname{Hom}_X(\mathcal{F}, \omega^\circ_X)$ là $\operatorname{Ext}^r_P(\mathcal{F}, \omega_P)$, và đây là đối ngẫu của $H^n(X, \mathcal{F})$.
- Vết là dạng tuyến tính ứng với cấu xạ đồng nhất của $\omega^\circ_X$.

*Phức.* Cho $\omega_P \to \mathcal{J}^\bullet$ là một giải thức nội xạ, và đặt $\mathcal{K}^j = \mathcal{H}om_P(\mathcal{O}_X, \mathcal{J}^j)$. Đây là bó các lát cắt của $\mathcal{J}^j$ bị bó iđêan của $X$ triệt tiêu, nên nó là một $\mathcal{O}_X$-môđun. Với mỗi $\mathcal{O}_X$-môđun $\mathcal{F}$ ta có $\operatorname{Hom}_P(\mathcal{F}, \mathcal{J}^j) = \operatorname{Hom}_X(\mathcal{F}, \mathcal{K}^j)$, vì iđêan này triệt tiêu ảnh của $\mathcal{F}$. Vậy $\operatorname{Hom}_X(-, \mathcal{K}^j)$ là khớp, và $\mathcal{K}^j$ là một $\mathcal{O}_X$-môđun nội xạ. Hơn nữa
$$ \operatorname{Ext}^i_P(\mathcal{F}, \omega_P) = H^i(\operatorname{Hom}_X(\mathcal{F}, \mathcal{K}^\bullet)) . $$ {#eq:sdua-change}
Các bó đối đồng điều của $\mathcal{K}^\bullet$ là các bó $\mathcal{E}xt^q(\mathcal{O}_X, \omega_P)$. Chúng mạch lạc trên $P$ theo @cor:sdua-ext-coherent, và iđêan của $X$ triệt tiêu chúng. Vậy chúng là các bó mạch lạc trên $X$.

*Sự chẻ ra.* Gọi $\mathcal{B}$ là ảnh của $\mathcal{K}^{r-1} \to \mathcal{K}^r$ và $\mathcal{Z}$ là hạt nhân của $\mathcal{K}^r \to \mathcal{K}^{r+1}$. Với $r = 0$, đặt $\mathcal{B} = 0$. Theo @lem:sdua-low-ext, dãy $0 \to \mathcal{K}^0 \to \cdots \to \mathcal{K}^{r-1} \to \mathcal{B} \to 0$ là khớp. Số hạng đầu tiên của dãy là nội xạ, nên nó tách ra làm hạng tử trực tiếp, và thương của $\mathcal{K}^1$ theo nó là nội xạ. Ta tiếp tục như vậy. Cuối cùng $\mathcal{B}$ là nội xạ, và $\mathcal{K}^{r-1} \to \mathcal{B}$ chẻ ra. Vậy $\mathcal{B}$ có một phần bù trong $\mathcal{K}^r$, và do đó cũng có một phần bù trong $\mathcal{Z}$, chẳng hạn $\mathcal{Z} = \mathcal{B} \oplus \mathcal{W}$. Ở đây $\mathcal{W} \cong \mathcal{Z}/\mathcal{B} = \omega^\circ_X$.

*Bậc cao nhất.* Cho $\mathcal{F}$ là một bó mạch lạc trên $X$. Các đối chu trình bậc $r$ trong $\operatorname{Hom}_X(\mathcal{F}, \mathcal{K}^\bullet)$ là $\operatorname{Hom}_X(\mathcal{F}, \mathcal{B}) \oplus \operatorname{Hom}_X(\mathcal{F}, \mathcal{W})$. Các đối bờ là hạng tử thứ nhất, vì $\mathcal{K}^{r-1} \to \mathcal{B}$ chẻ ra. Vậy @eq:sdua-change, @thm:sdua-projective-space và $N - r = n$ cho ta các đẳng cấu
$$ \eta_{\mathcal{F}} : \operatorname{Hom}_X(\mathcal{F}, \omega^\circ_X) \cong \operatorname{Ext}^r_P(\mathcal{F}, \omega_P) \cong H^n(X, \mathcal{F})^\vee , $$ {#eq:sdua-top}
tự nhiên theo $\mathcal{F}$. Ở bước cuối ta đã dùng @eq:shfc-closed: đối đồng điều của $\mathcal{F}$ trên $X$ và trên $P$ là như nhau.

*Vết.* Đặt $\operatorname{tr} = \eta_{\omega^\circ_X}(\operatorname{id})$, một dạng tuyến tính trên $H^n(X, \omega^\circ_X)$. Cho $\varphi : \mathcal{F} \to \omega^\circ_X$. Vì $\eta$ tự nhiên, ta có $\eta_{\mathcal{F}}(\varphi) = \operatorname{tr} \circ \varphi_\ast$. Vậy phép ghép cặp @eq:sdua-dualizing là song ánh $\eta_{\mathcal{F}}$ viết dưới một dạng khác. Các không gian đều hữu hạn chiều theo @thm:sfin-serre, và phép ghép cặp là hoàn hảo. $\square$
:::

## Các ví dụ đầu tiên

::: example ex:sdua-hypersurface (Các siêu mặt)
Cho $X \subset P = \mathbb{P}^N_k$ là lược đồ không điểm của một dạng $f$ bậc $d \geq 1$, với $N \geq 1$. Như trong @ex:sdua-quartic-again, ta được
$$ \omega^\circ_X = \mathcal{E}xt^1(\mathcal{O}_X, \omega_P) \cong \mathcal{O}_X(d - N - 1) . $$ {#eq:sdua-hypersurface}
Ở đây không cần điều kiện nào về các điểm kỳ dị. Với $X$ trơn và $N \geq 2$, đây là bó chính tắc, theo @cor:smo-hypersurface.
:::

::: example ex:sdua-planes-omega (Hai mặt phẳng có một điểm chung)
Cho $X = Y_1 \cup Y_2 \subset P = \mathbb{P}^4_k$ là lược đồ của Mục 5.1. Ở đây $r = 2$. Ta áp dụng $\mathcal{E}xt^\bullet(-, \omega_P)$ cho @eq:sdua-planes. Một mặt phẳng $Y$ trong $P$ có giải thức Koszul $0 \to \mathcal{O}(-2) \to \mathcal{O}(-1)^2 \to \mathcal{O} \to \mathcal{O}_Y \to 0$. Vậy $\mathcal{E}xt^2(\mathcal{O}_Y, \omega_P) = \mathcal{O}_Y(2 - 5) = \omega_Y$, và các bó $\operatorname{Ext}$ khác của $\mathcal{O}_Y$ bằng $0$. Với điểm chung, chỉ có $\mathcal{E}xt^4(k(P), \omega_P) = k(P)$ là khác $0$. Dãy khớp dài @eq:sdua-ext-long cho ta
$$ \omega^\circ_X = \mathcal{E}xt^2(\mathcal{O}_X, \omega_P) = \omega_{Y_1} \oplus \omega_{Y_2} , \qquad \mathcal{E}xt^3(\mathcal{O}_X, \omega_P) \cong k(P) . $$ {#eq:sdua-planes-omega}
Đẳng thức thứ nhất là điều đã dự đoán trong Mục 5.1. Đẳng cấu thứ hai tìm ra lớp đã gây trở ngại cho ta: $H^1(X, \mathcal{O}_X(-q))$ đối ngẫu với $\operatorname{Ext}^3_P(\mathcal{O}_X(-q), \omega_P)$, và với $q$ lớn thì không gian này là $H^0(k(P)(q)) = k$.
:::

Vậy các bậc thấp hơn của $X$ được kiểm soát bởi các bó $\mathcal{E}xt^q(\mathcal{O}_X, \omega_P)$ với $q > r$. Theo @cor:sdua-ext-coherent, các thớ của chúng là các môđun $\operatorname{Ext}$ trên các vành địa phương chính quy của $P$. Ta cần biết khi nào các môđun này triệt tiêu.

::: check chk:sdua-dualizing

1. Cho $X \subset \mathbb{P}^3_k$ là hợp của hai mặt phẳng khác nhau $Y_1$, $Y_2$. So sánh $\omega^\circ_X$ với $\omega_{Y_1} \oplus \omega_{Y_2}$ bằng các số $h^0(\omega^\circ_X(2))$ và $h^0(\omega_{Y_i}(2))$.
2. Cho $X$ có số chiều $n$, và cho $\mathcal{F}$ là một bó mạch lạc trên $X$ mà giá có số chiều nhỏ hơn $n$. Chỉ ra rằng $\operatorname{Hom}(\mathcal{F}, \omega^\circ_X) = 0$.
3. Cho $X = \{x_0^2 = 0\} \subset \mathbb{P}^1_k$. Tìm $\omega^\circ_X$ và số chiều của $H^0(X, \omega^\circ_X)$.
:::
