---
title: Ghi chú
source: content/D1-discrete-mathematics/08-partitions-stirling/notes.md
source_hash: "e6694d79"
translator: agent
reviewed_by: ""
---

## Lịch sử

J. Stirling đã đưa ra các bảng của cả hai loại số năm 1730, trong cuốn sách của ông về chuỗi và sai phân hữu hạn [@stirling1730]. Ông dùng chúng để chuyển đổi giữa các lũy thừa $x^n$ và các tích $x(x - 1) \cdots (x - k + 1)$, như trong @eq:ptn-powers và @prop:ptn-rising-expansion. Ý nghĩa của các số này như số đếm các phân hoạch và các chu trình xuất hiện muộn hơn nhiều. A. L. Cauchy viết các hoán vị thành tích của các chu trình vào đầu thế kỷ mười chín, và ông chứng minh rằng mỗi hoán vị có một phân tích chu trình duy nhất, như trong @thm:cycle-decomposition-unique.

G. Dobiński tính tổng chuỗi $\sum_m m^n/m!$ với các $n$ nhỏ năm 1877 [@dobinski1877], và tìm ra các số $1, 2, 5, 15, 52$ nhân với $e$. Đây là công thức của @exr:ptn-dobinski. C. S. Peirce tìm ra tam giác của @fig:ptn-bell-triangle năm 1880, trong công trình của ông về đại số logic. E. T. Bell nghiên cứu các số $B_n$ và chuỗi mũ của chúng năm 1934 [@bell1934], và từ đó các số này mang tên ông. Từ trước đó rất lâu, trò chơi phòng khách genji-kō của Nhật Bản, chơi với năm loại hương từ khoảng năm 1700, đã dùng 52 phân hoạch của một tập năm phần tử làm các mẫu hình của nó.

Các biểu đồ của phân hoạch số nguyên bắt nguồn từ N. M. Ferrers, và J. J. Sylvester dùng chúng vào những năm 1850 để chứng minh các đẳng thức bằng phép liên hợp, như trong @thm:conjugate-partition. P. A. MacMahon nghiên cứu các phân hoạch thành một số phần cho trước trong cuốn Combinatory Analysis năm 1915 của ông. G.-C. Rota đặt tên cho bảng của Mục 5 là “mười hai cách đếm” (the twelvefold way) trong các bài giảng của ông, và R. P. Stanley làm cho nó được biết đến rộng rãi [@stanley2012].

## Đi tiếp từ đây

Các số Stirling trở lại trong D2 Tổ hợp, cùng với các hàm sinh mũ của chúng và chỉ số chu trình của một nhóm hoán vị. Kiểu chu trình của một hoán vị là bước đầu tiên dẫn tới các lớp liên hợp của nhóm đối xứng, mà A3 Đại số trừu tượng nghiên cứu. Hai hoán vị liên hợp với nhau khi và chỉ khi chúng có cùng kiểu chu trình, như trong @exr:ptn-lean. Công thức của @exr:ptn-cycle-types đếm số phần tử của mỗi lớp. Các phân hoạch số nguyên của $n$ cũng đánh nhãn các biểu diễn bất khả quy của nhóm này. Trong P1 Xác suất, các số Bell là các mômen của một phân phối Poisson, như trong @exr:ptn-dobinski, và số chu trình của một hoán vị ngẫu nhiên là một ví dụ kinh điển. Trong phân tích thuật toán, các chu trình của một hoán vị đo khối lượng công việc của việc sắp xếp tại chỗ. Mathlib có `Nat.stirlingFirst`, `Nat.stirlingSecond`, `Nat.bell`, `Equiv.Perm.cycleType` và `Nat.Partition`, mà bài tập Lean sử dụng.

## Sách khác

[@graham1994, Section 6.1] trình bày cả hai loại số Stirling cùng với các hệ thức truy hồi của chúng, nhiều đẳng thức và phép chuyển đổi giữa lũy thừa và lũy thừa giai thừa. [@stanley2012, Sections 1.3 and 1.9] đếm các hoán vị theo chu trình và trình bày mười hai cách đếm với đủ mười hai ô. [@knuth2011, Sections 7.2.1.4 and 7.2.1.5] sinh mọi phân hoạch số nguyên và mọi phân hoạch tập hợp bằng máy tính, cùng với lịch sử của cả hai. [@andrews1976] là sách chuẩn về phân hoạch số nguyên, với phân hoạch liên hợp và các phân hoạch thành $k$ phần. [@wilf2006] cho các hàm sinh của các số Stirling và số Bell.
