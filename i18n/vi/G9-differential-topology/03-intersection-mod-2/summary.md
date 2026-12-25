---
title: "Tóm tắt"
source: content/G9-differential-topology/03-intersection-mod-2/summary.md
source_hash: "4345dd5c"
translator: agent
reviewed_by: ""
---

- Cho $X$ compact và $Z \subseteq N$ là một tập con đóng, với $\dim X + \dim Z = \dim N$. Tính chẵn lẻ của $\# g^{-1}(Z)$ là như nhau với mọi ánh xạ hoành $g$ đồng luân với $f$. Đó là số $I_2(f, Z)$ (@def:mint-intersection-number, @thm:mint-homotopy).
- Nếu $X = \partial W$ với $W$ compact và $f$ mở rộng được lên $W$ thì $I_2(f, Z) = 0$ (@thm:mint-boundary). Nếu $\dim X \geq 1$ và $f$ đồng luân với một ánh xạ hằng thì số này cũng là $0$ (@lem:mint-constant).
- Trên mặt xuyến, các vòng thuộc các lớp $(a, b)$ và $(c, d)$ có số giao $ad - bc$ modulo $2$, với các số nguyên bất kỳ (@prop:mint-torus-loops).
- Với một điểm $Z = \{y\}$, số giao là $\deg_2 f$. Ánh xạ đồng nhất có bậc $1$, nên một đa tạp compact có số chiều dương không có biên thì không co rút được (@prop:mint-degree, @prop:mint-contractible).
- Số $S \cdot S$ đếm các không điểm của một lát cắt của phân thớ pháp. Một đường cong đóng $C$ trong một mặt là đường cong một phía khi và chỉ khi $C \cdot C = 1$ (@lem:mint-sections, @prop:mint-one-sided).
- Trong $\mathbb{R}P^n$, các không gian con tuyến tính có số chiều bù nhau có số giao $1$, và nếu $n$ đa thức có các không điểm chung không suy biến thì số không điểm chung là $d_1 \cdots d_n$ modulo $2$ (@prop:mint-projective, @prop:mint-bezout).
- $W_2(f, \mathbf{y})$ là tính chẵn lẻ của số giao điểm với một tia từ $\mathbf{y}$ theo hầu hết mọi hướng (@prop:mint-winding).
- Nếu một siêu mặt liên thông là tập con đóng của một đa tạp đơn liên thì nó cắt đa tạp đó thành đúng hai phần, và siêu mặt này định hướng được (@thm:mint-separation).
- Một ánh xạ lẻ $S^n \to S^n$ có $\deg_2 f = 1$. Vậy $n$ hàm lẻ trên $S^n$ có một không điểm chung, và một siêu phẳng chia đôi $n$ tập bị chặn trong $\mathbb{R}^n$ (@thm:mint-odd-map, @cor:mint-common-zero, @cor:mint-ham-sandwich).
- Một phép đẩy theo $(1, \varepsilon, \varepsilon^2)$ làm cho phép thử bằng tia chính xác với các tọa độ nguyên (@alg:mint-ray-parity).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $I_2(f, Z)$ | số giao modulo 2 của ánh xạ $f$ với đa tạp con $Z$ | @sec:mint-number |
| $S \cdot Z$ | cùng số đó cho phép bao hàm của một đa tạp con compact $S$ | @sec:mint-number |
| $\deg_2 f$ | bậc modulo 2 của một ánh xạ liên tục | @sec:mint-degree |
| $W_2(f, \mathbf{y})$ | số vòng quấn modulo 2 của $f$ quanh một điểm | @sec:mint-separation |
