---
title: Bài tập
source: content/A3-groups/03-homomorphisms-quotients/exercises.md
source_hash: "ad7263da"
translator: agent
reviewed_by: ""
---

::: exercise exr:hom-test-maps {level=1}
Ánh xạ nào sau đây là đồng cấu? Hãy giải thích cho mỗi câu trả lời.

1. $\mathbb{Z} \to \mathbb{Z}$, $x \mapsto 3x$.
2. $\mathbb{R}^{\times} \to \mathbb{R}^{\times}$, $x \mapsto \lvert x \rvert$.
3. $(\mathbb{R}, +) \to (\mathbb{R}, +)$, $x \mapsto x^2$.
4. $\mathrm{GL}_2(\mathbb{R}) \to \mathrm{GL}_2(\mathbb{R})$, $A \mapsto A^{-1}$.
5. $\mathbb{Z}/6 \to \mathbb{Z}/3$, $a \mapsto a \bmod 3$.
6. $S_3 \to S_3$, $\sigma \mapsto (1\ 2)\sigma$.
:::

::: exercise exr:hom-kernels-images {level=1}
Tìm hạt nhân và ảnh của mỗi đồng cấu.

1. $\mathbb{Z} \to \mathbb{Z}/6$, $x \mapsto 4x \bmod 6$.
2. $\mathbb{C}^{\times} \to \mathbb{R}^{\times}$, $z \mapsto \lvert z \rvert$.
3. $D_4 \to \{1, -1\}$, biến các phép quay thành $1$ và các phép phản xạ thành $-1$.
4. $\mathbb{Z}/12 \to \mathbb{Z}/12$, $x \mapsto 3x$.
:::

::: exercise exr:hom-normal-d4 {level=1}
@fig:cos-opening vẽ mười nhóm con của $D_4$. Hãy xác định những nhóm con nào là chuẩn tắc, và kiểm tra rằng có sáu nhóm con như vậy.
:::

::: exercise exr:hom-aut-z8 {level=2}
Liệt kê các tự đẳng cấu của $\mathbb{Z}/8$ dưới dạng các ánh xạ $\mu_k$. Viết bảng của $\operatorname{Aut}(\mathbb{Z}/8)$, và chứng minh rằng nó đẳng cấu với nhóm bốn Klein, chứ không đẳng cấu với $\mathbb{Z}/4$.
:::

::: exercise exr:hom-center-dn {level=2}
Cho $n \geq 3$. Chứng minh rằng $Z(D_n) = \{e\}$ với $n$ lẻ, và $Z(D_n) = \{e, r^{n/2}\}$ với $n$ chẵn.
:::

::: exercise exr:hom-z2-mod-diagonal {level=2}
Chứng minh rằng $(\mathbb{Z} \times \mathbb{Z})/\langle (1, 1) \rangle \cong \mathbb{Z}$. $(\mathbb{Z} \times \mathbb{Z})/\langle (2, 0) \rangle$ là nhóm nào?
:::

::: exercise exr:hom-center-cyclic-quotient {level=2}
Cho $G$ là một nhóm với $G/Z(G)$ là nhóm cyclic. Chứng minh rằng $G$ là nhóm abel. Suy ra rằng không tồn tại nhóm $G$ cấp 8 với $|Z(G)| = 4$.
:::

::: exercise exr:hom-commutator-dn {level=2}
Cho $n \geq 3$. Chứng minh rằng $D_n' = \langle r^2 \rangle$. Tìm cấp của $D_n/D_n'$ cho cả hai trường hợp $n$ lẻ và chẵn.
:::

::: exercise exr:hom-homs-z6-z4 {level=2}
1. Tìm tất cả các đồng cấu từ $\mathbb{Z}/6$ vào $\mathbb{Z}/4$.
2. Chứng minh rằng số đồng cấu từ $\mathbb{Z}/m$ vào $\mathbb{Z}/n$ là $\gcd(m, n)$.
:::

::: exercise exr:hom-quotient-table {level=2 compute=true}
Hãy dùng gói của @alg:hom-quotient-table.

1. Dựng bảng của $S_4$ từ các phần tử sinh $(1\ 2\ 3\ 4)$ và $(1\ 2)$, và nhóm con $V$ sinh bởi $(1\ 2)(3\ 4)$ và $(1\ 3)(2\ 4)$. In bảng của $S_4/V$, và kiểm tra rằng nó không phải là nhóm abel.
2. Tìm cấp của sáu lớp kề, và giải thích vì sao $S_4/V \cong S_3$.
3. Làm tương tự cho $D_4$ và nhóm con các phép quay $\langle r \rangle$ của nó.
:::

::: exercise exr:hom-correspondence-proof {level=3}
Chứng minh @thm:hom-correspondence. Chứng minh rằng $\pi(H)$ là một nhóm con và $\pi^{-1}(\bar H)$ là một nhóm con chứa $N$, rằng hai ánh xạ là nghịch đảo của nhau, và rằng chúng bảo toàn quan hệ bao hàm, chỉ số và tính chuẩn tắc.
:::

::: exercise exr:hom-second-proof {level=3}
Chứng minh @thm:hom-second-isomorphism.
:::

::: exercise exr:hom-inner-center {level=3}
Chứng minh rằng $\operatorname{Inn}(G) \cong G/Z(G)$. Tìm $\operatorname{Inn}(D_4)$ và $\operatorname{Inn}(S_3)$.
:::

::: exercise exr:hom-aut-cyclic-proof {level=3}
Chứng minh @prop:hom-aut-cyclic.
:::

::: exercise exr:hom-no-onto-q8-z4 {level=3}
Chứng minh rằng không có đồng cấu toàn ánh nào từ $Q_8$ lên $\mathbb{Z}/4$, mặc dù $Q_8$ có các phần tử cấp 4.
:::

::: exercise exr:hom-squares {level=3}
Gọi $G^2$ là nhóm con của $G$ sinh bởi các bình phương $x^2$ của mọi phần tử. Chứng minh rằng $G^2$ là nhóm con chuẩn tắc, rằng mọi phần tử của $G/G^2$ đều bằng nghịch đảo của chính nó, và rằng $G' \subseteq G^2$.
:::

::: exercise exr:hom-noether-operators {level=4 source=noether1927}
Noether phát biểu các định lý đẳng cấu cho môđun, tức là các nhóm abel có toán tử. Cho $M$ là một nhóm abel, được viết với phép toán $+$, và cho $\Omega$ là một tập hợp. Giả sử mỗi $\omega$ thuộc $\Omega$ tác động lên $M$ bằng một đồng cấu $x \mapsto \omega x$. Một $\Omega$-nhóm con là một nhóm con $N$ với $\omega N \subseteq N$ với mọi $\omega$, và một $\Omega$-ánh xạ là một đồng cấu $\varphi$ với $\varphi(\omega x) = \omega\varphi(x)$.

1. Chứng minh rằng $\omega(x + N) = \omega x + N$ xác định tốt trên $M/N$ với một $\Omega$-nhóm con $N$.
2. Chứng minh rằng hạt nhân và ảnh của một $\Omega$-ánh xạ là các $\Omega$-nhóm con, và rằng đẳng cấu của @thm:hom-first-isomorphism là một $\Omega$-ánh xạ.
3. Phát biểu và chứng minh các định lý đẳng cấu thứ hai và thứ ba cho các $\Omega$-nhóm con.
4. Các $\Omega$-nhóm con là gì khi $\Omega$ rỗng, khi $\Omega$ là một trường $F$ tác động lên một không gian vectơ, và khi $\Omega = \{T\}$ với một toán tử tuyến tính $T$ trên một không gian vectơ?
:::
