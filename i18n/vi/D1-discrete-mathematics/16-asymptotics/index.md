---
title: Tiệm cận và thuật toán
source: content/D1-discrete-mathematics/16-asymptotics/index.md
source_hash: "35bd16c5"
translator: agent
reviewed_by: ""
---

Trên máy chủ mà chúng tôi dùng để thử các chương trình của chương này, sắp xếp trộn sắp xếp một danh sách một triệu số ngẫu nhiên trong chưa đầy nửa giây. Sắp xếp chèn cần gần bảy phút cho cùng danh sách đó. Máy là một, và cả hai chương trình đều ngắn. Sự khác biệt nằm ở cách số bước tăng theo độ dài của danh sách: như $n \log_2 n$ với sắp xếp trộn và như $n^2$ với sắp xếp chèn. Chương này đo tốc độ tăng như vậy. @fig:growth-curves cho thấy các hàm xuất hiện thường xuyên nhất.

::: figure fig:growth-curves {fig=d1-growth-curves width=1.0}
Các hàm $\log_2 n$, $n$, $n \log_2 n$, $n^2$ và $2^n$. (a) Thang tuyến tính, với $n$ đến 8; $2^n$ vẫn còn nhỏ hơn $n^2$ tại $n = 3$. (b) Thang dọc logarit, với $n$ đến 40: mỗi bước của thang nhân với 1000. Ở đó $2^n$ là một đường thẳng và bỏ xa mọi hàm khác.
:::

Mục đầu tiên xác định một bước của thuật toán là gì, và định nghĩa thời gian chạy là số bước lớn nhất trên các đầu vào có kích thước cho trước. Tìm kiếm nhị phân là ví dụ đầu tiên, với một bất biến vòng lặp chứng minh nó đúng. Các Mục 2 và 3 đưa ra ngôn ngữ của tốc độ tăng. Ký hiệu $O$, $\Omega$ và $\Theta$ giữ lại tốc độ tăng của một hàm và bỏ qua các hằng số nhân, và một danh sách ngắn các quy tắc làm phần lớn công việc. Sau đó ta so sánh logarit, lũy thừa, hàm mũ và giai thừa, và ta chặn các số điều hòa của Chương 15.

Bốn mục cuối áp dụng ngôn ngữ này vào thuật toán. Mục 4 chứng minh rằng sắp xếp chèn và sắp xếp trộn là đúng và đếm số phép so sánh của chúng. Mục 5 giải các hệ thức truy hồi của chia để trị, như Chương 6 đã báo trước, bằng định lý thợ ở một dạng đơn giản. Mục 6 tìm các đường đi ngắn nhất trong một đồ thị có trọng số bằng thuật toán Dijkstra. Mục 7 chứng minh rằng không phương pháp sắp xếp nào chỉ so sánh các phần tử có thể vượt sắp xếp trộn hơn một hằng số nhân, và giới thiệu các lớp P và NP.

## Mục tiêu

Học xong chương này, bạn có thể:

- đếm số bước của một thuật toán đơn giản trong trường hợp xấu nhất, và chứng minh thuật toán đúng bằng một bất biến vòng lặp;
- chứng minh các khẳng định với $O$, $\Omega$ và $\Theta$ từ định nghĩa, với các hằng số cụ thể, và bằng các quy tắc cho tổng và tích;
- sắp xếp các hàm thông dụng theo tốc độ tăng, và chặn các số điều hòa bằng logarit;
- chứng minh sắp xếp chèn và sắp xếp trộn là đúng và tìm số phép so sánh của chúng;
- giải các hệ thức truy hồi chia để trị bằng định lý thợ;
- chạy thuật toán Dijkstra và chứng minh nó đúng;
- chứng minh cận dưới $\log_2 n!$ cho sắp xếp bằng so sánh, và nói P và NP là gì.

## Kiến thức cần có

Từ F1, bạn cần [[function|hàm]], [[sequence|dãy]], [[proof-by-induction|quy nạp]] và [[strong-induction|quy nạp mạnh]] (@thm:strong-induction). Từ các chương trước, bạn cần [[permutation|hoán vị]] (Chương 2), định lý nhị thức (@prop:bin-expansion), hệ thức truy hồi của sắp xếp trộn từ Chương 6 (@ex:rec-merge). Bạn cũng cần [[graph-path|đường đi]] và [[graph-distance|khoảng cách]] trong đồ thị và tìm kiếm theo chiều rộng (@def:graph-distance, @alg:bfs), [[rooted-tree|cây có gốc]] và cây nhị phân (@prop:tree-binary-height), và [[indicator-variable|biến chỉ báo]] cùng với tính tuyến tính của kỳ vọng (@thm:linearity-expectation-finite). Mục 3 dùng logarit tự nhiên và một sự kiện về giới hạn từ giải tích; văn bản đánh dấu những chỗ này.
