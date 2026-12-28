---
title: "Tóm tắt"
source: content/G14-cohomology-of-schemes/05-serre-duality/summary.md
source_hash: "80421aac"
translator: agent
reviewed_by: ""
---

- Ta phân biệt nhóm $\operatorname{Ext}^i(\mathcal{F}, \mathcal{G})$ và bó $\mathcal{E}xt^i(\mathcal{F}, \mathcal{G})$. Với các bó mạch lạc, các thớ của bó này là các môđun $\operatorname{Ext}$ trên các vành địa phương (@cor:sdua-ext-coherent). Dãy phổ từ địa phương đến toàn cục nối hai đối tượng này với nhau (@thm:sdua-local-global), và sau khi xoắn đủ nhiều, chỉ còn các lát cắt toàn cục đóng góp (@prop:sdua-ext-twist).
- Trên $P = \mathbb{P}^n_k$, với mỗi bó mạch lạc $\mathcal{F}$, không gian $\operatorname{Ext}^i(\mathcal{F}, \omega_P)$ đối ngẫu với $H^{n-i}(P, \mathcal{F})$ (@thm:sdua-projective-space).
- Mọi lược đồ xạ ảnh $X \subseteq \mathbb{P}^N_k$ có số chiều $n$ đều có một bó đối ngẫu hóa, $\omega^\circ_X = \mathcal{E}xt^{N-n}(\mathcal{O}_X, \omega_P)$. Bó này không phụ thuộc vào phép nhúng (@thm:sdua-dualizing).
- Một vành địa phương Noether là Cohen-Macaulay nếu nó có một dãy chính quy có độ dài bằng số chiều của nó. Với một vành thương $B$ của một vành địa phương chính quy $A$ có số chiều $N$, điều này có nghĩa là $\operatorname{Ext}^i_A(B, A) = 0$ với $i > N - \dim B$ (@thm:sdua-cm-ext).
- Các vành chính quy, các siêu mặt trong chúng và các giao đầy đủ đều là Cohen-Macaulay. Hai mặt phẳng gặp nhau tại một điểm thì không (@prop:sdua-cm-rules, @ex:sdua-two-planes-depth).
- Đối ngẫu đúng ở mọi bậc khi và chỉ khi $X$ là Cohen-Macaulay và mọi thành phần có cùng số chiều. Một dạng khác của điều kiện này là $H^i(X, \mathcal{O}_X(-q)) = 0$ với $i < n$ và $q$ đủ lớn (@thm:sdua-duality).
- Trên một lược đồ xạ ảnh chuẩn tắc mà các thành phần có số chiều ít nhất là $2$, nhóm $H^1(X, \mathcal{O}_X(-q))$ bằng $0$ với $q$ đủ lớn (@cor:sdua-enriques-severi). Vậy các ước hữu hiệu dồi dào là liên thông (@cor:sdua-connected).
- Với một giao đầy đủ địa phương, $\omega^\circ_X = \omega_P|_X \otimes \Lambda^r(\mathcal{I}/\mathcal{I}^2)^\vee$ (@thm:sdua-local-complete-intersection). Với một lược đồ trơn, đó là bó chính tắc (@cor:sdua-smooth), và với một giao đầy đủ kiểu $(d_1, \dots, d_r)$, đó là $\mathcal{O}_X(\sum d_i - N - 1)$.
- Với một cấu xạ hữu hạn $f : X \to Y$ giữa các lược đồ xạ ảnh có cùng số chiều, ta có $f_\ast\omega^\circ_X = \mathcal{H}om(f_\ast\mathcal{O}_X, \omega^\circ_Y)$ (@prop:sdua-finite).
- Trên một đường cong xạ ảnh trơn, $H^1$ là không gian các phần chính modulo các lát cắt hữu tỉ. Vết $H^1(C, \Omega_C) \to k$ là tổng các thặng dư, và tổng này bằng $0$ với mỗi dạng hữu tỉ (@prop:sdua-repartitions, @thm:sdua-residues).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{Ext}^i_X(\mathcal{F}, \mathcal{G})$ | các hàm tử dẫn xuất của $\operatorname{Hom}(\mathcal{F}, -)$ trên các bó môđun | @sec:sdua-ext |
| $\mathcal{E}xt^i(\mathcal{F}, \mathcal{G})$ | các bó $\operatorname{Ext}$, tức là các hàm tử dẫn xuất của $\mathcal{H}om(\mathcal{F}, -)$ | @sec:sdua-ext |
| $V^\vee$ | đối ngẫu $\operatorname{Hom}_k(V, k)$ của một không gian vectơ | @sec:sdua-projective-space |
| $\omega^\circ_X$ | bó đối ngẫu hóa của một lược đồ xạ ảnh $X$ | @sec:sdua-dualizing |
| $\operatorname{tr}(\alpha)$ | vết của một lớp $\alpha \in H^n(X, \omega^\circ_X)$, một phần tử của $k$ | @sec:sdua-dualizing |
| $k(P)$ | trường thặng dư tại $P$, xem như một bó có thớ duy nhất khác $0$ là thớ tại $P$ | @sec:sdua-ext |
| $\Omega_K$ | các dạng vi phân hữu tỉ của một đường cong với trường hàm $K$ | @sec:sdua-residues |
| $\operatorname{Res}_P\omega$ | thặng dư của một dạng hữu tỉ tại một điểm | @sec:sdua-residues |
| $\operatorname{Tr}(\omega)$ | vết của một dạng qua một cấu xạ hữu hạn giữa các đường cong | @sec:sdua-residues |
| $f^!$ | liên hợp phải của $Rf_\ast$ với một cấu xạ riêng $f$ | @sec:sdua-grothendieck |
