---
title: Ghi chú
source: content/G5-algebraic-topology/02-fundamental-group/notes.md
source_hash: "a0e65966"
translator: agent
reviewed_by: ""
---

## Lịch sử

Poincaré định nghĩa nhóm cơ bản ở Mục 12 của *Analysis situs* năm 1895 [@poincare1895]. Ông đi đến khái niệm này từ các hàm đa trị, như $\log z$ và $\sqrt{z}$, mà giá trị thay đổi khi điểm chạy quanh một chu tuyến đóng; @exr:fgrp-poincare đi theo ý tưởng của ông. Ông dùng nhóm này để phân biệt các đa tạp có cùng các số Betti. Trong bổ sung thứ năm năm 1904 [@poincare1904], ông dựng một đa tạp ba chiều có đồng điều của mặt cầu nhưng có nhóm cơ bản không tầm thường. Sau đó ông hỏi liệu một đa tạp đóng ba chiều có nhóm cơ bản tầm thường có nhất thiết là mặt cầu hay không. Câu hỏi này là giả thuyết Poincaré.

Bài báo năm 1911 của Brouwer về các ánh xạ của đa tạp [@brouwer1911] định nghĩa bậc của một ánh xạ giữa hai đa tạp cùng số chiều và chứng minh rằng nó không đổi qua đồng luân. Với khái niệm này, ông chứng minh định lý điểm bất động cho quả cầu ở mọi số chiều; @thm:fgrp-brouwer là trường hợp hai chiều. Năm 1933, Borsuk chứng minh rằng một ánh xạ lẻ $S^n \to \mathbb{R}^n$ có một không điểm, cùng với định lý về các phủ đóng của @exr:fgrp-borsuk-antipodes [@borsuk1933]. Trong bài báo ấy, ông ghi Ulam là người đặt ra câu hỏi, nên @thm:fgrp-borsuk-ulam-two mang tên cả hai người. Hurewicz định nghĩa các nhóm đồng luân ở mọi chiều năm 1935 [@hurewicz1935]; nhóm cơ bản là nhóm đầu tiên trong số đó. Sách của Massey [@massey1991] là một giáo trình nhập môn trình bày các mặt, nhóm cơ bản và không gian phủ trước đồng điều, đúng thứ tự của tập sách này.

## Đi tiếp từ đây

Chương 3 tính nhóm cơ bản của các không gian dán từ những không gian đơn giản hơn, bằng định lý Seifert-van Kampen. Chương ấy chỉ ra rằng các vòng $a$ và $b$ của hình số tám không giao hoán, và tính nhóm của các đồ thị, của các mặt và của phần bù của nút ba lá. Chương 4 biến đường thẳng nằm trên đường tròn của @sec:fgrp-circle thành lý thuyết không gian phủ, và chứng minh $\pi_1(\mathbb{R}P^n) \cong \mathbb{Z}/2$ với $n \ge 2$. Chương 7 chứng minh các định lý của @sec:fgrp-applications ở mọi số chiều, với đồng điều thay cho $\pi_1$.

Chương này giải quyết những khẳng định mà các tập trước đã đưa ra mà không chứng minh. G1, Chương 7, phát biểu rằng $S^1$ không là một co rút của $D^2$, còn G1, Chương 4, và N3, Chương 6, phát biểu rằng $\mathbb{R}^2$ không đồng phôi với $\mathbb{R}^3$ (@cor:fgrp-no-retraction, @cor:fgrp-plane-not-space). G1, Chương 4, và N3, Chương 6, cho các đường và các không gian liên thông đường mà chương này lấy làm điểm xuất phát, và N3, Chương 4, cho số Lebesgue mà chứng minh của @prop:fgrp-homotopy-lifting dùng đến. Trong G1, Chương 12, @prop:fsp-homotopy-paths đọc một đồng luân như một đường trong một không gian ánh xạ, nên một đồng luân đường giữa các vòng là một đường trong không gian các vòng. N2, Chương 12, định nghĩa số vòng quấn của một đường cong bằng một tích phân đường, và Mục 2.7 chỉ ra rằng nó chính là bậc.

Trong Mathlib [@mathlib2026], một đồng luân giữa các đường giữ cố định đầu mút là `Path.Homotopy`, và các đường đồng luân đường với nhau là `Path.Homotopic` (@def:fgrp-path-homotopy). Nhóm cơ bản là `FundamentalGroup`, và grupoit cơ bản là `FundamentalGroupoid` (@def:fgrp-fundamental-group). Phép đổi điểm gốc của @thm:fgrp-basepoint là `FundamentalGroup.fundamentalGroupMulEquivOfPath`. Đồng cấu cảm sinh là `FundamentalGroup.map` (@def:fgrp-induced). Hai phần của @thm:fgrp-homotopy-invariance là `FundamentalGroupoidFunctor.homotopicMapsNatIso` và `FundamentalGroupoidFunctor.equivOfHomotopyEquiv`, được phát biểu cho grupoit cơ bản. @prop:fgrp-product là `FundamentalGroupoidFunctor.prodIso`. Một không gian đơn liên là `SimplyConnectedSpace`, và `simply_connected_iff_loops_nullhomotopic` là dạng của @def:fgrp-simply-connected theo các vòng. Đường tròn là `AddCircle p`, đường thẳng modulo $p$. Bậc của một vòng là `AddCircle.windingNumber` (@def:fgrp-loop-degree), và @thm:fgrp-circle là `AddCircle.windingNumberIso`, mà @exr:fgrp-lean-circle dùng đến. Chúng tôi không tìm thấy @thm:fgrp-brouwer, @thm:fgrp-borsuk-ulam-two hay @prop:fgrp-sphere trong Mathlib; chúng là mới.

## Sách khác

Hatcher [@hatcher2002, Section 1.1] trình bày phần lớn các Mục 2.2 đến 2.6, với cùng cách chứng minh $\pi_1(S^1) \cong \mathbb{Z}$ bằng phép nâng và với định lý Borsuk-Ulam cho $S^2$. Munkres [@munkres2000, Chapter 9] trình bày cùng nội dung chi tiết hơn, cùng với định lý cơ bản của đại số và các định lý về mặt cầu. Massey [@massey1991, Chapter 2] định nghĩa nhóm cơ bản và tính $\pi_1(S^1)$, còn Chương 5 của ông trình bày không gian phủ tổng quát. Fulton [@fulton1995] đi theo chiều ngược lại. Ông bắt đầu từ tích phân đường và số vòng quấn trong mặt phẳng, như N2. Với số vòng quấn, ông chứng minh định lý cơ bản của đại số, định lý điểm bất động và định lý về các điểm xuyên tâm đối. Không gian phủ và nhóm cơ bản chỉ đến ở một phần sau. Mục 2.7 là cầu nối giữa hai thứ tự ấy.
