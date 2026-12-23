---
title: "Tóm tắt"
source: content/G12-lie-groups/02-exponential-map/summary.md
source_hash: "27d2fdbe"
translator: agent
reviewed_by: ""
---

- Nếu $[X, Y] = 0$ thì $\exp X \exp Y = \exp(X + Y)$ (@lem:gexp-commuting). Một nhóm con rời rạc của $\mathbb{R}^n$ có một cơ sở gồm các vectơ độc lập (@lem:gexp-discrete). Vậy một nhóm Lie abel liên thông là $T^k \times \mathbb{R}^{n - k}$ (@thm:gexp-abelian).
- Vận tốc trái của $\exp X(t)$ là $\beta(\operatorname{ad} X) X'$ với $\beta(z) = (1 - e^{-z})/z$ (@thm:gexp-derivative). Vậy $\exp$ là một vi phôi địa phương tại $X$ đúng khi $\operatorname{ad} X$ không có trị riêng $2\pi i k$ nào với một số nguyên $k \ne 0$ (@cor:gexp-regular).
- Nếu $C(|X| + |Y|) < \ln 2$ với một chuẩn có $|[X, Y]| \le C|X||Y|$ thì $\exp X \exp Y = \exp(X * Y)$. Ở đây $X * Y$ là một tích phân (@thm:gexp-bch-integral), và là một chuỗi các móc với một cận cho phần dư (@thm:gexp-dynkin). Nó bắt đầu bằng @eq:gexp-low. Với một đại số Lie lũy linh, nó hữu hạn và đúng với mọi $X$ và $Y$ (@prop:gexp-nilpotent).
- Hai nhóm Lie đẳng cấu địa phương đúng khi các đại số Lie của chúng đẳng cấu (@cor:gexp-local-group).
- Tọa độ loại một và loại hai là các bản đồ ở gần $e$ (@prop:gexp-coordinates). Trong tọa độ loại một, tích, nghịch đảo và mọi đồng cấu là giải tích (@prop:gexp-analytic).
- Một đồng cấu liên tục thì trơn (@thm:gexp-continuous-smooth), nên cấu trúc trơn của một nhóm Lie được xác định bởi tôpô của nó (@cor:gexp-unique-smooth).
- Một nhóm Lie không có nhóm con nhỏ (@prop:gexp-no-small-subgroups). Một nhóm compact địa phương, trên một nhóm con mở, là một giới hạn của các nhóm Lie (@thm:gexp-gleason-yamabe).
- Một hệ thức truy hồi tính các phần của $X * Y$ (@prop:gexp-recursion). Một phương pháp tách có sai số cỡ $h$, và một phương pháp đối xứng có sai số cỡ $h^2$ (@prop:gexp-splitting).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\exp X$ | ánh xạ mũ của $G$ tại $X \in \mathfrak{g}$ | @sec:gexp-abelian |
| $g^{-1} g'$ | vận tốc trái của một đường cong $g(t)$ trong $G$ | @sec:gexp-derivative |
| $\beta(z)$ | chuỗi lũy thừa của $(1 - e^{-z})/z$ | @sec:gexp-derivative |
| $\ell(w)$ | chuỗi lũy thừa của $\log w/(w - 1)$ tại $1$ | @sec:gexp-bch |
| $X * Y$ | phần tử $\log(\exp X \exp Y)$ của $\mathfrak{g}$, cho bởi chuỗi | @sec:gexp-bch |
| $Z_n$ | phần bậc $n$ của $X * Y$ | @sec:gexp-bch |
| $\kappa(z)$ | chuỗi lũy thừa của $\frac{z}{2} \coth \frac{z}{2}$ | @sec:gexp-computing |
