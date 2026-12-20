---
title: Ghi chú
source: content/G5-algebraic-topology/01-homotopy/notes.md
source_hash: "91ed6643"
translator: agent
reviewed_by: ""
---

## Lịch sử

*Analysis situs* năm 1895 của Poincaré [@poincare1895] khởi đầu tôpô đại số, với các số Betti và nhóm cơ bản của Chương 2, vốn đến từ các biến dạng của các đường cong đóng. Bài báo năm 1911 của Brouwer về các ánh xạ của đa tạp [@brouwer1911] dùng các họ ánh xạ liên tục một cách có hệ thống. Ông định nghĩa bậc của một ánh xạ, chứng tỏ rằng nó không thay đổi trong một họ như vậy, và chứng minh định lý điểm bất động cho quả cầu bằng phương pháp này.

Hurewicz định nghĩa các nhóm đồng luân ở mọi chiều năm 1935 [@hurewicz1935]. Sách của Hatcher [@hatcher2002, Chapter 0] cho dạng của @thm:htpy-collapse và @prop:htpy-hep-retract mà chương này dùng.

Năm 1966, Stong chứng tỏ rằng một không gian $T_0$ hữu hạn là một thứ tự bộ phận, và rằng việc bỏ đi những điểm mà ngày nay gọi là điểm đập quyết định kiểu đồng luân [@stong1966]. Bài báo của ông chứng minh @thm:htpy-stong. Cùng năm đó, McCord chứng minh rằng mỗi phức đơn hình hữu hạn có một mô hình hữu hạn, không gian các mặt của nó, với một tương đương đồng luân yếu từ phức vào không gian đó [@mccord1966]. Vậy các không gian hữu hạn, dù nhỏ, mang đồng điều của mọi đa diện hữu hạn. Sách của Barmak [@barmak2011] trình bày cả hai kết quả và lý thuyết về sau, lý thuyết này cũng nghiên cứu khi nào một không gian hữu hạn tương đương đồng luân với một không gian nhỏ hơn qua một dạng yếu hơn của việc bỏ điểm.

## Đi tiếp từ đây

Chương 2 xây dựng nhóm cơ bản, bất biến đầu tiên của kiểu đồng luân, và chứng tỏ rằng đường tròn không co rút được. Điều này giải quyết hai khẳng định còn bỏ ngỏ của chương này: rằng $S^1$ không phải là một co rút của $D^2$, và rằng các chữ cái dạng đường tròn không co rút được. Chương 3 quay lại các đồ thị: @prop:htpy-graph-wedge trở thành phép tính nhóm cơ bản của chúng, và hình số tám được chứng tỏ là không có kiểu đồng luân của đường tròn. Chương 5 xây dựng các phức CW và chứng minh rằng các cặp CW có tính chất mở rộng đồng luân. Mục 7.5 tính đồng điều của đường tròn bốn điểm, và định lý McCord của @exr:htpy-mccord nối các không gian hữu hạn của @sec:htpy-finite với các phức đơn hình của Chương 6.

Trong Mathlib [@mathlib2026], một đồng luân của các ánh xạ là `ContinuousMap.Homotopy`, và các ánh xạ đồng luân với nhau là `ContinuousMap.Homotopic`. Một đồng luân tương đối với một tập là `ContinuousMap.HomotopyRel`, và `ContinuousMap.HomotopicRel.equivalence` là dạng tương đối của @thm:htpy-equivalence-relation. Một tương đương đồng luân là `ContinuousMap.HomotopyEquiv`. Một ánh xạ đồng luân không là `ContinuousMap.Nullhomotopic`, và một không gian co rút được là `ContractibleSpace`, với `contractible_iff_id_nullhomotopic` là @exr:htpy-contractible-id. Đồng luân đường thẳng của @prop:htpy-convex là `ContinuousMap.Homotopy.affine`, và `Convex.contractibleSpace` cùng `StarConvex.contractibleSpace` nói rằng các tập lồi và các tập hình sao là co rút được. Mathlib không có các phép co rút biến dạng hay các trụ ánh xạ của không gian. Các không gian hữu hạn là `AlexandrovDiscrete`, với thứ tự của chúng trong `Specialization`, nhưng các điểm đập và các lõi chưa có trong Mathlib.

## Sách khác

Hatcher [@hatcher2002, Chapter 0] bao quát cùng nội dung với các Mục 1.2 đến 1.6, với các phức tế bào ngay từ đầu và các chứng minh đầy đủ của @prop:htpy-hep-retract và @prop:htpy-retract-converse. Munkres [@munkres2000, Chapter 9] định nghĩa đồng luân và đồng luân đường thẳng rồi đi tiếp đến nhóm cơ bản. Barmak [@barmak2011, Chapter 1] là nơi để đọc thêm về các không gian hữu hạn, các điểm đập và các lõi.
