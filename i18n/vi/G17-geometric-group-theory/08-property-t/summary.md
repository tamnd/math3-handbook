---
title: "Tóm tắt"
source: content/G17-geometric-group-theory/08-property-t/summary.md
source_hash: "7778add4"
translator: agent
reviewed_by: ""
---

- Cặp $(S, \varepsilon)$ là một cặp Kazhdan của $G$ nếu mỗi biểu diễn unita có một vectơ $(S, \varepsilon)$-bất biến đều có một vectơ bất động $\neq 0$ (@def:kazh-pair). Nhóm $G$ có tính chất (T) nếu nó có một cặp như vậy (@def:kazh-property-t). Khi đó vectơ bất động ở gần vectơ hầu bất biến (@lem:kazh-near).
- Một nhóm có tính chất (T) là hữu hạn sinh (@thm:kazh-generated), và abel hóa của nó là hữu hạn (@cor:kazh-abelian). Nếu nó amenable, thì nó hữu hạn (@thm:kazh-amenable).
- Với một nhóm hữu hạn sinh, tính chất (T) cũng có nghĩa là mỗi tác động đẳng cự afin lên một không gian Hilbert có một điểm bất động (@thm:kazh-delorme-guichardet). Vậy nhóm giữ cố định một đỉnh trong mỗi cây mà nó tác động lên không đảo cạnh (@cor:kazh-fa).
- Nếu đồ thị liên kết liên thông và $\lambda_1 > \frac12$, thì $G$ có tính chất (T) (@thm:kazh-zuk, @cor:kazh-triangular). Một nhóm vô hạn có bảy phần tử sinh là một ví dụ (@ex:kazh-seven).
- Cặp gồm $\mathbb{Z}^2 \rtimes SL(2, \mathbb{Z})$ và $\mathbb{Z}^2$ có tính chất (T) tương đối (@thm:kazh-relative). Cùng với tính sinh bị chặn, từ đó suy ra rằng $SL(3, \mathbb{Z})$ có tính chất (T) (@thm:kazh-sl3).
- Các thương hữu hạn của một nhóm có tính chất (T) tạo thành một họ đồ thị giãn nở nếu cấp của chúng tiến ra vô cùng (@thm:kazh-margulis).
- Nếu $\Delta^2 - \varepsilon\Delta$ là một tổng các bình phương trong $\mathbb{R}[G]$, thì $G$ có tính chất (T) (@prop:kazh-ozawa). Một sai số nhỏ của một nghiệm số chỉ làm mất một phần nhỏ của $\varepsilon$ (@prop:kazh-rounding).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{H}^G$ | các vectơ của $\mathcal{H}$ mà $G$ giữ cố định | @sec:kazh-pairs |
| $\alpha(g)$ | một phép đẳng cự afin $x \mapsto \pi(g)x + b(g)$ | @sec:kazh-affine |
| $b(g)$ | đối chu trình, ảnh của $0$ dưới $\alpha(g)$ | @sec:kazh-affine |
| $L(S)$ | đồ thị liên kết của tập $S$ | @sec:kazh-zuk |
| $\lambda_1$ | trị riêng dương nhỏ nhất của $1 - A$ | @sec:kazh-zuk |
| $\mu_v$ | độ đo của vectơ $v$ trên xuyến $\mathbb{T}^2$ | @sec:kazh-sl3 |
| $e(x)$ | số $e^{2\pi ix}$ | @sec:kazh-sl3 |
| $\Gamma(G/N)$ | đồ thị Cayley của thương $G/N$ | @sec:kazh-expanders |
| $\mathbb{R}[G]$ | vành nhóm của $G$ | @sec:kazh-computer |
| $\Delta$ | phần tử $\lvert S \rvert - \sum_{s \in S} s$ của vành nhóm | @sec:kazh-computer |
