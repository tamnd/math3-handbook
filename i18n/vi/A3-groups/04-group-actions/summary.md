---
title: Tóm tắt
source: content/A3-groups/04-group-actions/summary.md
source_hash: "1e0e403a"
translator: agent
reviewed_by: ""
---

- Một tác động của một nhóm $G$ lên một tập $X$ là một quy tắc $g \cdot x$ với $e \cdot x = x$ và $g \cdot (h \cdot x) = (gh) \cdot x$ (@def:act-action). Một tác động chính là một đồng cấu $G \to S_X$, và nó trung thành khi đồng cấu này là đơn ánh.
- Các quỹ đạo $G \cdot x$ tạo thành một phân hoạch của $X$. Nhóm con ổn định $G_x$ là một nhóm con, và $G_{g \cdot x} = g G_x g^{-1}$. Một tác động có một quỹ đạo là bắc cầu.
- Định lý quỹ đạo-nhóm con ổn định: $|G \cdot x| = [G : G_x]$, nên $|G| = |G \cdot x| \cdot |G_x|$ (@thm:act-orbit-stabilizer). Hình lập phương có $6 \cdot 4 = 24$ phép quay, và chúng tác động lên bốn đường chéo như $S_4$.
- Định lý Cayley: mọi nhóm cấp $n$ là một nhóm con của $S_n$, qua tác động lên chính nó bằng phép nhân bên trái. Tác động lên các lớp kề của một nhóm con có chỉ số $n$ cho một đồng cấu tới $S_n$, và do đó một nhóm con có chỉ số là số nguyên tố nhỏ nhất chia hết $|G|$ thì chuẩn tắc.
- Với phép liên hợp, các quỹ đạo là các lớp liên hợp, với $|\operatorname{cl}(x)| = [G : C_G(x)]$, và một nhóm con $H$ có $[G : N_G(H)]$ nhóm con liên hợp. Phương trình lớp là $|G| = |Z(G)| + \sum [G : C_G(x_i)]$.
- Một $p$-nhóm tác động lên $X$ thỏa mãn $|X| \equiv |X^P| \pmod p$. Vậy một $p$-nhóm khác $\{e\}$ có tâm khác $\{e\}$, và mọi nhóm cấp $p^2$ đều là abel.
- Bổ đề Burnside: số quỹ đạo bằng số điểm bất động trung bình (@thm:act-burnside). Nó đếm được 6 cách tô màu một lưới 2 nhân 2, 14 vòng cổ gồm sáu hạt với hai màu và 10 cách tô các mặt của một hình lập phương bằng hai màu.
- Định lý Cauchy: nếu một số nguyên tố $p$ chia hết $|G|$ thì $G$ có một phần tử cấp $p$ (@thm:act-cauchy). Chứng minh cho $\mathbb{Z}/p$ xoay các bộ $p$ phần tử có tích $e$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $G \cdot x$ | quỹ đạo của $x$ | @sec:act-orbits |
| $G_x$ | nhóm con ổn định của $x$ | @sec:act-orbits |
| $X^g$ | các điểm được $g$ giữ cố định | @sec:act-orbits |
| $X^G$ | các điểm được mọi phần tử của $G$ giữ cố định | @sec:act-orbits |
| $\operatorname{cl}(x)$ | lớp liên hợp của $x$ | @sec:act-class-equation |
| $C_G(x)$ | tâm hóa tử của $x$ | @sec:act-class-equation |
| $N_G(H)$ | chuẩn hóa tử của nhóm con $H$ | @sec:act-class-equation |
