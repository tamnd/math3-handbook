---
title: "Ghi chú"
source: content/D13-posets-lattices-matroids/02-linear-extensions/notes.md
source_hash: "fd80a8e5"
translator: agent
reviewed_by: ""
---

## Lịch sử

E. Szpilrajn chứng minh năm 1930 rằng mỗi thứ tự bộ phận mở rộng được thành một thứ tự toàn phần [@szpilrajn1930]. S. S. Kislitsyn phát biểu giả thuyết $1/3$-$2/3$ năm 1968. Năm 1976 M. L. Fredman công bố bài báo “How good is the information theory bound in sorting?” [@fredman1976]. Bản thảo [@aireschanpakpanova2026, Section 1] nói rằng Kislitsyn và Fredman đề xuất giả thuyết một cách độc lập. N. Linial chứng minh trường hợp độ rộng $2$ năm 1984, trong một bài báo về phép trộn [@linial1984].

J. Kahn và M. Saks chứng minh hằng số $3/11$ cho mọi tập sắp thứ tự năm 1984 [@kahnsaks1984]. Năm 1991, J. Kahn và N. Linial đưa ra một chứng minh dễ hơn cho hằng số yếu hơn $1/(2e)$ bằng bất đẳng thức Brunn-Minkowski [@kahnlinial1991]. Họ phát biểu một bước cho các cặp có vị trí trung bình bằng nhau. Bản thảo [@aireschanpakpanova2026, Lemma 2.1] nhận xét rằng chứng minh của họ bao hàm trường hợp tổng quát, và @exr:lnx-centroid chứng minh trường hợp này. Bài tổng quan [@chanpak2025, Section 13] kể thêm về các cận đã biết. G. Brightwell, S. Felsner và W. T. Trotter nâng hằng số lên $(5 - \sqrt{5})/10$ năm 1995 [@brightwellfelsnertrotter1995]. G. Brightwell chứng minh giả thuyết cho các nửa thứ tự năm 1989 [@brightwell1989]. G. Brightwell và P. Winkler chứng minh năm 1991 rằng việc đếm các mở rộng tuyến tính là #P-đầy đủ [@brightwellwinkler1991]. Bất đẳng thức của B. Grünbaum về các vật lồi có từ năm 1960 [@grunbaum1960].

## Đi tiếp từ đây

Chương 3 hỏi cần bao nhiêu mở rộng tuyến tính để xác định một tập sắp thứ tự, và số này là số chiều. Chương 5 nghiên cứu dàn $J(P)$ các tập dưới, là các tập dùng làm chỉ số cho bảng của @alg:lnx-count. Chương 6 giải thích các giá trị của $\Omega(P, m)$ tại các số $m$ âm bằng luật thuận nghịch, với hàm Möbius. Ngoài cuốn sách này, cuốn sách D20 đã được lên kế hoạch, Mở rộng tuyến tính và số chiều của thứ tự, đi tiếp từ chương này. Nó bàn về độ phức tạp của việc đếm, việc sinh ngẫu nhiên và việc sắp xếp khi chỉ có thông tin bộ phận.

## Sách khác

[@stanley2012, Chapter 3] trình bày các tập sắp thứ tự, dàn các tập dưới và đa thức thứ tự.

Mathlib có định lý `extend_partialOrder`, kiểu `LinearExtension` và ánh xạ `toLinearExtension` [@mathlib2026]. @exr:lnx-lean-extension dùng định lý thứ nhất trong số đó.
