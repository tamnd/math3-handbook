---
title: "Một mã tốt cần những gì"
source: content/D5-coding-theory/01-codes-channel/07-chan-limits.md
source_hash: "58382df7"
translator: agent
reviewed_by: ""
---

Một mã tốt có tốc độ cao, khoảng cách tối thiểu lớn và bộ giải mã nhanh, và các yêu cầu này kéo ngược chiều nhau. Bảng dưới đây liệt kê các mã mà ta đã gặp.

| Mã | $(n, M, d)$ | tốc độ $R$ | khoảng cách tương đối $\delta$ |
|:--|:--|:--|:--|
| mã chẵn lẻ độ dài 3 | $(3, 4, 2)$ | $0.67$ | $0.67$ |
| mã lặp độ dài $n$ | $(n, 2, n)$ | $1/n$ | $1$ |
| mã độ dài 6 tìm được bằng tìm kiếm | $(6, 8, 3)$ | $0.5$ | $0.5$ |
| mã Hamming của A1 | $(7, 16, 3)$ | $0.57$ | $0.43$ |
| mã Hamming độ dài $2^r - 1$ | $(2^r - 1, 2^{n - r}, 3)$ | $1 - r/n$ | $3/n$ |

Mỗi họ từ bỏ một yêu cầu. Các mã lặp giữ $\delta = 1$, nhưng tốc độ của chúng dần tới 0. Các mã Hamming có tốc độ gần 1 và một bộ giải mã nhanh, nhưng $\delta \to 0$ (@ex:chan-hamming-family). Với các mã ngẫu nhiên của @thm:chan-shannon-bsc, ta không biết bộ giải mã nhanh nào.

## Mặt phẳng tốc độ và khoảng cách

Vẽ mỗi mã thành điểm $(\delta, R)$ của hình vuông đơn vị. Các mã có độ dài lớn tùy ý đạt được những điểm nào? Chương 4 trả lời một phần. Theo cận Singleton, không mã độ dài $n$ nào nằm trên đường thẳng $R = 1 - \delta + 1/n$, nên các mã dài tốt nhất cũng chỉ đến gần đường thẳng $R = 1 - \delta$. Phép đếm các quả cầu rời nhau trong @ex:chan-no-six trở thành cận Hamming $R \le 1 - h(\delta/2)$ cho các mã nhị phân dài, theo @thm:chan-ball-entropy. Theo hướng ngược lại, một cách chọn tham lam các từ mã đạt được $R \ge 1 - h(\delta)$ với mọi $\delta < 1/2$, tức là cận Gilbert và Varshamov. Đường cong tốt nhất nằm đâu đó giữa các cận này, và không ai biết nó ở đâu.

Mặt phẳng này cũng tách các lỗi do một đối thủ chọn khỏi các lỗi do ngẫu nhiên. Để sửa mọi kiểu gồm $pn$ lỗi, một mã cần $d \ge 2pn + 1$, nên $\delta > 2p$. Khi đó cận Hamming giới hạn tốc độ của nó ở khoảng $1 - h(p)$, và các cận của Chương 4 đẩy giới hạn này xuống thấp hơn. Các lỗi ngẫu nhiên dễ chịu hơn: @thm:chan-shannon-bsc đạt được mọi tốc độ nhỏ hơn $1 - h(p)$, vì bộ giải mã được phép thất bại trên các kiểu lỗi hiếm.

## Giải mã nhanh

Giải mã theo từ mã gần nhất bằng tìm kiếm (@alg:chan-nearest) mất khoảng $Mn = n 2^{Rn}$ bước với một mã nhị phân, điều này là vô vọng với độ dài 1000. Mã Hamming của A1 tránh được phép tìm kiếm: hội chứng của nó chỉ ra bit sai. Phần còn lại của tập này xây dựng các mã có đủ đại số để giải mã chúng nhanh. Chương 2 bắt đầu với các mã tuyến tính và hội chứng của chúng. Phần II xây dựng các mã Reed-Solomon, BCH và Reed-Muller với các bộ giải mã đại số, và Phần IV xây dựng các mã giãn nở giải mã được trong thời gian tuyến tính và các bộ giải mã danh sách vượt quá nửa khoảng cách tối thiểu.

## Entropy và dung lượng {#sec:chan-information}

Hàm $h$ của @sec:chan-entropy là entropy của một bit ngẫu nhiên bằng 1 với xác suất $x$. P5 (Lý thuyết thông tin) định nghĩa entropy của một biến ngẫu nhiên bất kỳ, thông tin tương hỗ của hai biến ngẫu nhiên, và dung lượng của một kênh bất kỳ. Nó chứng minh định lý Shannon và phần đảo ở dạng tổng quát đó, và phần đảo của @prop:chan-shannon-converse là trường hợp của kênh nhị phân đối xứng.

## Các mã để nén {#sec:chan-link-d12 link=D12}

Mã hóa nguồn loại bỏ phần dư thừa để tiết kiệm chỗ, ngược với chương này. D12 xây dựng các [[prefix-code|mã tiền tố]], trong đó không từ mã nào là phần đầu của một từ mã khác, và chứng minh rằng các [[huffman-code|mã Huffman]] cho độ dài trung bình nhỏ nhất với các tần số chữ cái cho trước. Một mã tiền tố có các từ mã với độ dài khác nhau, nên nó không phải là một mã khối.

## Khoảng cách trong giải tích {#sec:chan-link-n3 link=N3}

N3 gặp [[hamming-distance|khoảng cách Hamming]] (@def:ms-hamming-distance) như một trong những ví dụ đầu tiên về không gian mêtric, bên cạnh khoảng cách chỉnh sửa (@def:ms-edit-distance). Khoảng cách chỉnh sửa còn đếm cả các phép chèn và xóa, và phù hợp với các kênh làm mất hoặc thêm ký hiệu.

::: check chk:chan-limits
1. Đặt các mã của bảng vào mặt phẳng của $\delta$ và $R$. Những mã nào nằm phía trên đường thẳng $R = 1 - \delta$, và những mã nào nằm trên đường thẳng đó?
2. Một mã nhị phân phải sửa mọi kiểu gồm 10 lỗi trong các từ độ dài 100. Khoảng cách tối thiểu nhỏ nhất mà nó có thể có là bao nhiêu?
3. Vì sao bộ giải mã Hamming của A1 không cần phép tìm kiếm của @alg:chan-nearest?
:::
