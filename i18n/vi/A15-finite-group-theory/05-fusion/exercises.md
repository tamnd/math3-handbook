---
title: "Bài tập"
source: content/A15-finite-group-theory/05-fusion/exercises.md
source_hash: "50b9b8dd"
translator: agent
reviewed_by: ""
---

::: exercise exr:fusn-sylow-three {level=1}
Cho $G$ là $A_4$, $S_4$ hoặc $A_5$, và cho $P$ là một 3-nhóm con Sylow. Tìm các lớp fusion của $P$ và nhóm $\operatorname{Foc}_G(P)$ trong mỗi trường hợp.
:::

::: exercise exr:fusn-focal-symmetric {level=1}
Cho $P = \langle (1\ 2\ 3\ 4), (1\ 3) \rangle \le S_5$.

1. Tìm trực tiếp $P \cap (S_5)'$, và so sánh nó với $\operatorname{Foc}_{S_5}(P)$ trong @ex:fusn-focal-five.
2. Nhóm $P_1 = P \times \langle (5\ 6) \rangle$ là một 2-nhóm con Sylow của $S_6$. Chứng minh rằng $\operatorname{Foc}_{S_6}(P_1)$ đẳng cấu với $D_4$.
:::

::: exercise exr:fusn-normal-sylow {level=1}
Cho $p$-nhóm con Sylow $P$ chuẩn tắc trong $G$. Chứng minh rằng $N_G(P)$ kiểm soát fusion trong $P$. Cũng chứng minh rằng một nhóm con $W \le P$ đóng yếu trong $P$ khi và chỉ khi $W \trianglelefteq G$.
:::

::: exercise exr:fusn-semidihedral {level=1}
Cho $P = \langle r, s : r^8 = s^2 = 1,\ srs = r^3 \rangle$ là nhóm nửa nhị diện cấp 16.

1. Tìm các phần tử cấp 2 của $P$ và các lớp liên hợp của chúng trong $P$.
2. Cho $P$ là một 2-nhóm con Sylow của $G$. $G$ có thể có bao nhiêu lớp phần tử cấp 2?
3. Chứng minh rằng nhóm $\mathrm{GL}_2(3)$ cấp 48 có hai lớp như thế. 2-nhóm con Sylow của nó là nửa nhị diện.
:::

::: exercise exr:fusn-index-p {level=2}
Cho $P$ là một $p$-nhóm con Sylow của $G$, và đặt $R = P \cap O^p(G)$.

1. Chứng minh rằng các phát biểu sau tương đương: $G$ có một nhóm con chuẩn tắc chỉ số $p$, $O^p(G) \ne G$, $\operatorname{Foc}_G(P) \ne P$.
2. Chứng minh rằng $\operatorname{Foc}_G(P) = P'R$.
3. Tìm ba nhóm $R$, $P'$ và $\operatorname{Foc}_G(P)$ với $p = 2$ và $G = D_4$, $S_4$, $\mathrm{GL}_3(2)$.
:::

::: exercise exr:fusn-dihedral {level=2}
Cho 2-nhóm con Sylow $P$ của $G$ là nhóm nhị diện cấp $2^n \ge 8$, và cho $G$ không có nhóm con nào chỉ số 2. Chứng minh rằng mọi phần tử cấp 2 trong $G$ liên hợp với nhau.
:::

::: exercise exr:fusn-trivial-intersection {level=2}
Cho $P \cap gPg^{-1} = 1$ với mỗi $g \in G$ mà $gPg^{-1} \ne P$. Chứng minh rằng $N_G(P)$ kiểm soát fusion trong $P$. Tìm một nhóm $G$ có tính chất này và một số nguyên tố $p$ sao cho $P$ không cyclic và không chuẩn tắc trong $G$.
:::

::: exercise exr:fusn-extensions {level=2}
Từ @lem:fusn-inherit, ta biết rằng nhóm con và nhóm thương của một nhóm $p$-lũy linh là $p$-lũy linh.

1. Chứng minh rằng $G \times H$ là $p$-lũy linh nếu $G$ và $H$ là $p$-lũy linh.
2. Tìm một nhóm $G$ có một nhóm con chuẩn tắc $N$ sao cho $N$ và $G/N$ là 3-lũy linh còn $G$ thì không.
3. Chứng minh rằng $G$ là $p$-lũy linh nếu $G/Z(G)$ là $p$-lũy linh.
:::

::: exercise exr:fusn-residual {level=2}
Chứng minh rằng $G$ là $p$-lũy linh khi và chỉ khi cấp của $O^p(G)$ nguyên tố cùng nhau với $p$. Chứng minh rằng khi đó $O^p(G)$ là $p$-phần bù chuẩn tắc.
:::

::: exercise exr:fusn-nilpotent {level=2}
Chứng minh rằng một nhóm hữu hạn là lũy linh khi và chỉ khi nó là $p$-lũy linh với mỗi số nguyên tố $p$.
:::

::: exercise exr:fusn-cyclic-two {level=2}
Cho các 2-nhóm con Sylow của $G$ là cyclic. Từ @thm:fusn-frobenius, suy ra rằng $G$ là 2-lũy linh. Vì sao lập luận này không dùng được với $p = 3$?
:::

::: exercise exr:fusn-embedded-normalizers {level=2}
Cho $M$ là một nhóm con $p$-nhúng mạnh của $H$.

1. Chứng minh rằng $N_H(Q) \le M$ với mỗi $p$-nhóm con $Q \ne 1$ của $M$.
2. Chứng minh rằng $M$ chứa tâm hóa tử trong $H$ của mỗi phần tử cấp $p$ của $M$.
3. Chứng minh rằng $O_p(H) = 1$.
:::

::: exercise exr:fusn-minimal {level=3}
Cho $G$ là một nhóm hữu hạn không phải là $p$-lũy linh, và cho mọi nhóm con thực sự của $G$ là $p$-lũy linh. Chứng minh rằng $G$ có một $p$-nhóm con Sylow chuẩn tắc $P$, và rằng có một số nguyên tố $q \ne p$ sao cho $G = PQ$ với một $q$-nhóm con Sylow cyclic $Q$. Cho một ví dụ với $p = 2$ và một ví dụ với $p = 3$.
:::

::: exercise exr:fusn-essential-s6 {level=3}
Cho $G = S_6$, $p = 2$ và $P = \langle (1\ 2\ 3\ 4), (1\ 3), (5\ 6) \rangle$. Tìm mọi nhóm con cốt yếu của $P$ và chuẩn hóa tử của chúng trong $G$.
:::

::: exercise exr:fusn-psl {level=1}
Cho $p$ là một số nguyên tố và $G = \mathrm{PSL}_2(p)$. Chứng minh rằng một $p$-nhóm con Sylow $P$ của $G$ không có nhóm con cốt yếu nào. Tìm số lớp fusion của $P$ với $p$ lẻ.
:::

::: exercise exr:fusn-burnside {level=3}
Cho $P$ là một $p$-nhóm con Sylow abel của $G$.

1. Từ @thm:fusn-frobenius, suy ra: nếu $N_G(P) = C_G(P)$, thì $G$ là $p$-lũy linh. Đây là @thm:tnsf-burnside.
2. Cho $p$ lẻ và là ước nguyên tố nhỏ nhất của $|G|$, và cho $P \cong \mathbb{Z}/p \times \mathbb{Z}/p$. Chứng minh rằng $G$ là $p$-lũy linh. Chứng minh rằng điều này sai với $p = 2$.
:::

::: exercise exr:fusn-patterns {level=4 compute=true}
Cho $P$ là một $p$-nhóm. Với mỗi nhóm con $Q \le P$ có $C_P(Q) \le Q$, chọn một nhóm $B_Q$ với $\operatorname{Aut}_P(Q) \le B_Q \le \operatorname{Aut}(Q)$ sao cho $\operatorname{Aut}_P(Q)$ là một $p$-nhóm con Sylow của $B_Q$. Các hạn chế của mọi ánh xạ trong các nhóm $B_Q$ sinh ra một kiểu fusion trên $P$. Viết một chương trình tìm mọi cách chọn với $P = D_4$ và với $P = Q_8$, và tìm các lớp fusion của các phần tử ứng với mỗi cách chọn. Tìm một nhóm hữu hạn cho mỗi kiểu. Những kiểu nào chỉ khác nhau bởi một tự đẳng cấu của $P$?
:::

::: exercise exr:fusn-lean {level=2 lean=true}
Cho $P$ là một $p$-nhóm con Sylow abel và chuẩn tắc của $G$.

1. Cho $x, y \in P$ fusion với nhau. Chứng minh rằng $y = hxh^{-1}$ với một $h \in G$ nào đó có cấp nguyên tố cùng nhau với $p$.
2. Phát biểu và chứng minh trong Lean sự kiện đứng sau điều đó: nếu $g$ và $h$ nằm trong cùng một lớp kề của một nhóm con abel $P$, thì $gxg^{-1} = hxh^{-1}$ với mọi $x \in P$.
:::

## Cùng trao đổi

- *Dạy lại.* Giải thích cho một người bạn vì sao phép quay nửa vòng của một hình vuông trở thành liên hợp với một phép phản xạ trong $S_4$ nhưng không trong $D_4$. Dùng các tấm thẻ ghi các số từ 1 đến 4.
- Định lý Alperin là một phép quy nạp đi từ các nhóm con lớn đến các nhóm con nhỏ. Điều gì sẽ hỏng nếu phép quy nạp bắt đầu với $A = 1$?
- Hệ fusion của $S_4$ và hệ fusion của $S_5$ tại số nguyên tố 2 bằng nhau. Ta có thể đọc được những tính chất nào của một nhóm từ các hệ fusion của nó tại mọi số nguyên tố, và những tính chất nào thì không?
- Dự án: dùng chương trình của Mục 5.9 để liệt kê các lớp fusion của các phép đối hợp trong các nhóm $\mathrm{PSL}_2(q)$ với $q \le 17$ lẻ. Với những $q$ nào thì 2-nhóm con Sylow có cấp 4, 8 và 16? So sánh với @exr:fusn-dihedral.
