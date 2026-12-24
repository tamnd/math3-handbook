---
title: "Tóm tắt"
source: content/N20-geometric-measure-theory/08-currents/summary.md
source_hash: "429a3cf9"
translator: agent
reviewed_by: ""
---

- Đối khối lượng là giá trị lớn nhất trên các $m$-vectơ đơn có độ dài đơn vị, và chuẩn khối lượng là đối ngẫu của nó (@def:curr-comass).
- Một dòng là một phiếm hàm tuyến tính liên tục trên các dạng, với $\partial T(\omega) = T(d\omega)$ (@def:curr-current). Khối lượng là nửa liên tục dưới (@eq:curr-lsc). Một dòng có khối lượng hữu hạn là một độ đo với một trường $m$-vectơ (@prop:curr-finite-mass).
- Một phép đồng luân từ $f$ đến $g$ cho $g_\# T - f_\# T = \partial Q + R$ (@thm:curr-homotopy). Một nón lấp một dòng không có biên, với $\mathbf{M} \le \frac{R}{m+1} \mathbf{M}(T)$ (@cor:curr-cone).
- Các dòng chuẩn tắc có ảnh Lipschitz (@prop:curr-lipschitz-image). Ở số chiều cao nhất, chúng là các hàm có biến phân bị chặn (@thm:curr-top-dimension), và là hằng số nếu không có biên (@cor:curr-constancy).
- Các dòng khả trường có số bội nguyên, và các dòng nguyên còn có biên khả trường (@def:curr-integral).
- Khối lượng của các lát cắt thỏa mãn $\int \mathbf{M}(\langle T, f, r \rangle) \, dr \le L \, \mathbf{M}(T)$ (@thm:curr-slicing). Hầu hết mọi lát cắt của một dòng nguyên là dòng nguyên (@prop:curr-integral-slices).
- Chuẩn phẳng cho phép một phần lấp và một phần còn lại (@def:curr-flat-norm). Ở đối chiều $1$, một dòng nguyên không có biên là một tổng các biên của các tập lồng nhau (@thm:curr-codim-one).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{D}^m(U)$, $\mathcal{D}_m(U)$ | các $m$-dạng có giá compact trong $U$, và các $m$-dòng trên $U$ | @sec:curr-currents |
| $\lVert \varphi \rVert$, $\lVert \xi \rVert$ | đối khối lượng của một $m$-đối vectơ $\varphi$, và chuẩn khối lượng của một $m$-vectơ $\xi$ | @sec:curr-comass |
| $\partial T$ | biên của một dòng $T$ | @sec:curr-currents |
| $[\![M]\!]$ | dòng lấy tích phân trên một mặt có định hướng $M$ | @sec:curr-currents |
| $\mathbf{M}(T)$, $\lVert T \rVert$ | khối lượng của $T$, và độ đo khối lượng của nó | @sec:curr-currents |
| $T \llcorner h$ | thu hẹp của $T$ bởi một hàm hoặc một dạng $h$ | @sec:curr-currents |
| $f_\# T$ | ảnh của $T$ qua một ánh xạ $f$ | @sec:curr-pushforward |
| $\langle T, f, r \rangle$ | lát cắt của $T$ theo $f$ tại $r$ | @sec:curr-slicing |
| $\mathbf{F}(T)$, $\mathbf{F}_{\mathbb{Z}}(T)$ | chuẩn phẳng của $T$, và cũng số đó với các dòng nguyên | @sec:curr-flat-norm |
