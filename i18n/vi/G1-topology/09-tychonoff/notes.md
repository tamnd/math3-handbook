---
title: Ghi chú
source: content/G1-topology/09-tychonoff/notes.md
source_hash: "c67aee7d"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1930, Andrey Tychonoff chứng minh rằng một tích của số bản sao tùy ý của đoạn $[0, 1]$ là compact, và dùng điều này để nhúng các không gian chính quy hoàn toàn vào các không gian compact [@tychonoff1930]. Trong một bài báo ngắn năm 1935 về một không gian hàm, ông phát biểu định lý cho các tích của các không gian compact tùy ý, kèm nhận xét rằng chứng minh năm 1930 vẫn dùng được mà không cần thay đổi [@tychonoff1935]. Eduard Čech đưa ra chứng minh chi tiết đầu tiên của định lý tổng quát vào năm 1937, trong bài báo cũng dựng compact hóa $\beta X$ như một bao đóng trong một khối lập phương [@cech1937]. Marshall Stone tìm ra cùng không gian đó trong cùng năm bằng các đại số Boole, và với một không gian rời rạc, nó là không gian các siêu lọc của @thm:tych-beta-n [@stone1937].

Chứng minh của Mục 2, bằng siêu lọc, bắt nguồn từ các ghi chú năm 1937 của Henri Cartan về bộ lọc [@cartan1937], và Bourbaki đã biến nó thành chứng minh chuẩn. James Alexander công bố bổ đề tiền cơ sở của ông năm 1939 [@alexander1939]. John Kelley chứng minh năm 1950 rằng định lý Tychonoff kéo theo tiên đề chọn [@kelley1950], cùng năm với bài báo của ông về lưới [@kelley1950conv]. N. G. de Bruijn và Paul Erdős chứng minh định lý của họ về tô màu năm 1951, và tính compact của các tích là một trong các cách để chứng minh nó [@debruijn1951].

## Đi tiếp từ đây

Chương 10 dùng khối lập phương Hilbert compact $[0, 1]^{\mathbb{N}}$ để chứng minh định lý mêtric hóa Urysohn. Chương 12 chỉ ra rằng tôpô của hội tụ điểm trên một không gian hàm là một tôpô tích, nên định lý Tychonoff áp dụng được ở đó. Trong N7, định lý Banach-Alaoglu đặt hình cầu đơn vị của một không gian đối ngẫu vào một tích các đoạn và nhận được tính compact yếu-$*$ của nó từ @thm:tych-tychonoff. Không gian $\beta \mathbb{N}$ mang các giới hạn dọc theo siêu lọc, chúng cho một giới hạn của mỗi dãy bị chặn và một chứng minh ngắn của định lý Hindman trong tổ hợp. Các khối lập phương Cantor $\{ 0, 1 \}^J$ là các không gian Stone của các đại số Boole tự do, nên đối ngẫu Stone của F2 gặp chương này ở đó.

## Sách khác

[@munkres2000, Chapter 5] chứng minh định lý Tychonoff bằng một họ tối đại có tính chất giao hữu hạn, và dựng compact hóa Stone-Čech. [@engelking1989, Sections 3.2 and 3.6] chứng minh định lý và trình bày đầy đủ $\beta X$ và $\beta \mathbb{N}$, cùng với chứng minh rằng $\beta \mathbb{N}$ có $2^{\mathfrak{c}}$ điểm. Trong Mathlib, định lý Tychonoff là `isCompact_univ_pi` cho các tích của các tập compact, và instance `Pi.compactSpace` cho các tích của các không gian compact [@mathlib2026]. Chứng minh ở đó dùng siêu lọc, như trong Mục 2. Hội tụ trong một tích là `tendsto_pi_nhds`, compact hóa Stone-Čech là `StoneCech` với ánh xạ `stoneCechUnit` và phép mở rộng `stoneCechExtend`, và bổ đề tiền cơ sở Alexander là `isCompact_generateFrom`.
