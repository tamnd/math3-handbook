---
title: "Tóm tắt"
source: content/D7-extremal-combinatorics/02-erdos-stone-simonovits/summary.md
source_hash: "4a2e78b7"
translator: agent
reviewed_by: ""
---

- Thương $\operatorname{ex}(n, \mathcal{H})/\binom{n}{k}$ không tăng theo $n$, nên mật độ Turán $\pi(\mathcal{H})$ tồn tại, và mỗi giá trị $\operatorname{ex}(m, \mathcal{H})$ cho một cận trên của nó (@prop:esst-density-exists).
- Siêu bão hòa: một siêu đồ thị có mật độ ít nhất $\pi(\mathcal{H}) + \varepsilon$ và có $n$ lớn thì có ít nhất $\delta n^{v(\mathcal{H})}$ bản sao của $\mathcal{H}$. Ở đây $\delta > 0$ phụ thuộc vào $\mathcal{H}$ và $\varepsilon$ (@thm:esst-supersaturation).
- Với $n$ lớn, nhiều hơn $n^{k - 1/t^{k-1}}$ cạnh thì buộc có một siêu đồ thị $k$-phần đầy đủ với $t$ đỉnh trong mỗi lớp (@thm:esst-erdos-partite). Vậy các siêu đồ thị $k$-phần có mật độ 0.
- Một siêu đồ thị thổi phồng có cùng mật độ với siêu đồ thị ban đầu (@thm:esst-blowup). Cùng với định lý Turán, điều này cho định lý Erdős-Stone (@thm:esst-erdos-stone), và $\pi(H) = 1 - 1/(\chi(H) - 1)$ với mỗi đồ thị $H$ có cạnh.
- Với $(1 - \frac{1}{r} + \varepsilon) \frac{n^2}{2}$ cạnh, các phần có thể có kích thước $c \log n$ (@thm:esst-log), và một đồ thị ngẫu nhiên cho thấy $\log n$ là cấp tốt nhất (@prop:esst-log-sharp).
- Lấy đồ thị nối của một đồ thị không chứa $C_4$ và một cặp ghép, ta được một đồ thị không chứa khối bát diện. Vậy $\operatorname{ex}(n, K_{2,2,2})$ ít nhất là $\frac{n^2}{4}$ cộng với một hằng số dương nhân $n^{3/2}$ (@thm:esst-octahedron).
- Với $K_4^{(3)}$, cách dựng Turán và phép đếm hai cách của de Caen cho $\frac{5}{9} \le \pi(K_4^{(3)}) \le \frac{2}{3}$ (@prop:esst-turan-construction và @thm:esst-decaen). Giá trị chính xác vẫn còn mở.
- Không siêu đồ thị $k$-đều nào có mật độ Turán nằm hẳn giữa 0 và $k!/k^k$ (@cor:esst-jump). Với đồ thị, mọi số trong $[0, 1)$ là một điểm nhảy. Với $k \ge 3$ điều này sai, và câu hỏi liệu $\frac{2}{9}$ có phải là một điểm nhảy với $k = 3$ hay không vẫn còn mở.
- Một phép tìm kiếm với một $m$ nhỏ và phép lấy trung bình có làm tròn (@alg:esst-average) cho $\pi(K_4^{(3)}) < 0.6260$ từ $\operatorname{ex}(7, K_4^{(3)}) = 23$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{ex}(n, \mathcal{H})$ | số cạnh lớn nhất của một siêu đồ thị $k$-đều trên $n$ đỉnh không chứa $\mathcal{H}$ | @sec:esst-density |
| $\pi(\mathcal{H})$ | mật độ Turán của siêu đồ thị | @sec:esst-density |
| $K^{(k)}(t)$ | siêu đồ thị $k$-phần đầy đủ với $t$ đỉnh trong mỗi lớp | @sec:esst-partite |
| $\mathcal{H}(t)$ | siêu đồ thị thổi phồng của $\mathcal{H}$ với $t$ bản sao của mỗi đỉnh | @sec:esst-blowup |
| $K_{r+1}(t)$ | đồ thị đa phần đầy đủ với $r + 1$ phần kích thước $t$ | @sec:esst-opening |
| $K_s^{(k)}$ | siêu đồ thị $k$-đều trên $s$ đỉnh có mọi tập $k$ phần tử là cạnh | @sec:esst-tetrahedron |
