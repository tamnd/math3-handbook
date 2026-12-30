---
title: "Tóm tắt"
source: content/C13-monte-carlo-methods/02-generating-random-variables/summary.md
source_hash: "5e0577a0"
translator: agent
reviewed_by: ""
---

- Một số thực kép đều $U = 2^{-53} \lfloor B / 2^{11} \rfloor$ đều trên một lưới gồm $2^{53}$ điểm, và $\lvert \mathbb{E} g(U) - \int_0^1 g \rvert \le L \, 2^{-54}$ với $g$ có hằng số Lipschitz $L$ (@prop:rvgn-float-uniform). Nó không bao giờ nhận giá trị $1$.
- Các bộ $d$ số của một bộ sinh đồng dư nhân tính nằm trên ít hơn $(d! \, m)^{1/d}$ siêu phẳng song song (@thm:rvgn-lcg-lattice). RANDU dùng $15$ mặt phẳng trong ba chiều.
- Phương pháp nghịch đảo bằng tìm kiếm tuần tự tốn $1 + \mathbb{E} X$ phép so sánh, và một bảng chỉ dẫn làm cho nó nhanh (@prop:rvgn-sequential-search).
- Một hàm kẹp giữ nguyên phân phối của một bộ lấy mẫu loại bỏ và giảm số lần tính $f$ xuống $M - \int s$ (@prop:rvgn-squeeze). Mọi mật độ lõm loga đều có một hàm bao có diện tích $4$ (@prop:rvgn-log-concave-envelope).
- Một điểm đều của $C_h$ cho $V/U$ có mật độ $h / \int h$, và $C_h$ có diện tích $\frac12 \int h$ (@thm:rvgn-ratio-of-uniforms).
- Ziggurat là một bộ lấy mẫu loại bỏ có đề xuất được lấy mẫu bằng phương pháp hợp thành (@thm:rvgn-ziggurat). Với $128$ lớp, một vòng cho phân phối chuẩn chấp nhận với xác suất $0.9878$.
- Lũy thừa bậc ba của một biến chuẩn đã tịnh tiến, được hiệu chỉnh bằng phép loại bỏ, cho phân phối gamma (@thm:rvgn-marsaglia-tsang). Các ánh xạ tuyến tính của các vectơ có tọa độ chuẩn cho các vectơ Gauss, và các vectơ có tọa độ chuẩn sau khi chuẩn hóa cho các điểm đều trên mặt cầu.
- Phép xáo bài Fisher-Yates và lấy mẫu hồ chứa là chính xác, và một quá trình Poisson nhận được từ các khoảng cách mũ hoặc từ một số đếm Poisson các biến đều đã sắp xếp.
- Các phép kiểm định chỉ tìm ra những khuyết điểm mà chúng tìm kiếm. Lý thuyết giả sử các biến đều là chính xác.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\varphi$ | mật độ chuẩn tắc | @sec:rvgn-opening |
| $\Lambda$ | các vectơ nguyên $c$ với $c_1 + c_2 a + \dots + c_d a^{d-1} \equiv 0 \pmod m$ | @sec:rvgn-uniform |
| $\psi$ | tích phân của $dx/(1 + x^2)$ trên đường thẳng thực, tức là nửa vòng quay, dùng bên ngoài mật độ chuẩn | @sec:rvgn-inverse |
| $s$ | một hàm kẹp, $0 \le s \le f$ | @sec:rvgn-rejection |
| $C_h$ | miền $\{ (u, v) : 0 < u \le \sqrt{h(v/u)} \}$ | @sec:rvgn-ratio-uniforms |
| $\sigma$ | phân phối đều trên mặt cầu $S^{d-1}$ | @sec:rvgn-gamma-vectors |
| $\rho$ | cường độ của một quá trình Poisson | @sec:rvgn-combinatorial |
