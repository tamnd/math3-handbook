---
title: Tóm tắt
source: content/A3-groups/06-symmetric-alternating/summary.md
source_hash: "e1cf6600"
translator: agent
reviewed_by: ""
---

- Mọi hoán vị là một tích các chu trình rời nhau, duy nhất nếu không kể thứ tự các thừa số (@thm:alt-cycle-decomposition). Các chu trình là các quỹ đạo của $\langle \sigma \rangle$, và cấp là lcm của các độ dài chu trình.
- Phép liên hợp đặt lại nhãn: $\sigma (a_1\ \dots\ a_k) \sigma^{-1} = (\sigma(a_1)\ \dots\ \sigma(a_k))$. Hai hoán vị liên hợp với nhau trong $S_n$ khi và chỉ khi chúng có cùng kiểu chu trình (@thm:alt-conjugacy), và một lớp có $n!/\prod_k k^{m_k} m_k!$ phần tử (@prop:alt-class-size).
- Các chuyển vị sinh ra $S_n$, và các chuyển vị kề cũng vậy (@prop:alt-transpositions-generate). Dấu là một đồng cấu, một chuyển vị là lẻ, và một $k$-chu trình có dấu $(-1)^{k-1}$ (@prop:alt-sign-hom).
- Nhóm thay phiên $A_n$ là hạt nhân của dấu, có cấp $n!/2$ (@def:alt-alternating-group). Nó được sinh bởi các 3-chu trình (@prop:alt-three-cycles-generate).
- Một lớp của $S_n$ nằm trong $A_n$ tách thành hai lớp của $A_n$ khi và chỉ khi tâm hóa tử nằm trong $A_n$, tức là khi các độ dài chu trình là lẻ và đôi một khác nhau (@prop:alt-class-split). $A_4$ có các lớp $1, 3, 4, 4$ và $A_5$ có các lớp $1, 15, 20, 12, 12$.
- Trong trò chơi mười lăm ô, một đường đi của ô trống từ ô gốc về ô gốc tạo ra một hoán vị chẵn (@prop:alt-fifteen-puzzle), và mọi hoán vị chẵn đều đạt được. Trong khối Rubik, hoán vị của các góc và của các cạnh có cùng dấu (@prop:alt-rubik-parity), và nhóm có $43\,252\,003\,274\,489\,856\,000$ phần tử.
- $A_5$ là đơn, nhờ cỡ các lớp của nó (@thm:alt-a5-simple), và nhóm các phép quay của khối hai mươi mặt đều cũng vậy. $A_n$ là đơn với $n \geq 5$, nhờ các hoán tử tạo ra một 3-chu trình (@thm:alt-an-simple), và các nhóm con chuẩn tắc của $S_n$ là $\{e\}$, $A_n$ và $S_n$ (@cor:alt-normal-sn).
- Một chuỗi ổn định hóa cho $|G|$ bằng tích các cỡ quỹ đạo cơ sở (@prop:alt-chain-order) và kiểm tra tính thuộc bằng phép sàng (@alg:alt-sift). Bổ đề Schreier cho các phần tử sinh của một nhóm con ổn định (@lem:alt-schreier), và thuật toán Schreier-Sims xây dựng chuỗi từ các phần tử sinh (@alg:alt-schreier-sims).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $A_n$ | nhóm thay phiên gồm các hoán vị chẵn của $n$ điểm | @sec:alt-sign |
