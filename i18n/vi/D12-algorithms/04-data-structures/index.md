---
title: "Cấu trúc dữ liệu: đống, cây tìm kiếm cân bằng và băm"
source: content/D12-algorithms/04-data-structures/index.md
source_hash: "fdebf1d7"
translator: agent
reviewed_by: ""
---

Chèn các khóa $1, 2, \dots, 1000$ vào một cây tìm kiếm nhị phân, một lần theo thứ tự tăng dần và một lần theo một thứ tự ngẫu nhiên. @fig:dst-tree-heights cho thấy chiều cao của cây sau mỗi lần chèn. Theo thứ tự tăng dần, mỗi khóa mới trở thành con phải của khóa trước, và cây là một đường đi có chiều cao 999. Khi đó một phép tìm kiếm khóa 1000 đi qua 1000 nút. Theo một thứ tự ngẫu nhiên, chiều cao vẫn nhỏ: nó bằng 19 ở cuối lần chạy này. Một cây AVL, cây sửa lại hình dạng của nó sau mỗi lần chèn, có chiều cao 9 ngay cả trên các khóa đã sắp xếp.

::: figure fig:dst-tree-heights {fig=d12-dst-opening width=0.85}
Chiều cao của một cây tìm kiếm sau mỗi lần trong 1000 lần chèn các khóa $1, \dots, 1000$, trên thang lôgarit. Chèn theo thứ tự đã sắp xếp vào một cây tìm kiếm thông thường cho một đường đi, có chiều cao $i - 1$ sau $i$ khóa. Chèn ngẫu nhiên kết thúc ở chiều cao 19, và chèn theo thứ tự đã sắp xếp vào một cây AVL cho chiều cao $\lfloor \log_2 i \rfloor$, kết thúc ở 9.
:::

Một cấu trúc dữ liệu lưu một tập khóa sao cho các thao tác mà một chương trình cần là nhanh. Trước hết, chương này cố định các thao tác: từ điển tìm kiếm, chèn và xóa các khóa, và hàng đợi ưu tiên tìm và lấy ra khóa nhỏ nhất. Sau đó nó đưa ra ba họ cấu trúc. Đống tạo ra một hàng đợi ưu tiên với $O(\log n)$ bước cho mỗi thao tác, và chúng làm cho thuật toán Dijkstra nhanh. Cây tìm kiếm giữ các khóa theo thứ tự. Chúng nhanh trên các đầu vào ngẫu nhiên, và các cây tìm kiếm cân bằng, cây AVL và cây đỏ đen, nhanh trên mọi đầu vào. Bảng băm từ bỏ thứ tự của các khóa. Đổi lại, một phép tìm kiếm tốn $O(1)$ bước theo kỳ vọng, và với một hàm băm ngẫu nhiên, điều này đúng với mọi tập khóa.

Chương dùng mỗi loại chi phí của Chương 1. Đống và các cây cân bằng được phân tích trong trường hợp xấu nhất, cây tìm kiếm ngẫu nhiên được phân tích theo trung bình, và băm được phân tích theo kỳ vọng trên một hàm băm ngẫu nhiên. Các bảng tăng kích thước bằng cách gấp đôi có các cận khấu hao.

## Mục tiêu

Học xong chương này, bạn có thể:

- phân biệt một kiểu dữ liệu trừu tượng với một cấu trúc dữ liệu, và cho biết chi phí của từ điển và hàng đợi ưu tiên với mỗi cấu trúc của chương;
- giảm một khóa trong một đống nhị phân trong $O(\log n)$ bước, chạy thuật toán Dijkstra trong $O(m \log n)$ bước, và hợp nhất hai đống nhị thức;
- tìm kiếm, chèn và xóa trong một cây tìm kiếm nhị phân, và tính độ sâu trung bình của một cây tìm kiếm ngẫu nhiên;
- quay một cây tìm kiếm, chứng minh rằng một cây AVL có $n$ nút có chiều cao nhỏ hơn $1.45 \log_2(n + 2)$, và chèn vào nó với nhiều nhất hai phép quay;
- kiểm tra các quy tắc của một cây đỏ đen, chứng minh cận chiều cao của nó, và đọc nó như một cây 2-3-4;
- dựng một bảng băm bằng nối chuỗi hoặc bằng dò tuyến tính, chứng minh rằng một họ hàm băm là phổ quát, và chặn chi phí kỳ vọng của một phép tìm kiếm.

## Kiến thức cần có

Từ Chương 1, bạn cần máy RAM theo từ (@def:amz-word-ram), chi phí trong trường hợp xấu nhất và chi phí khấu hao (@def:amz-worst-case, @def:amz-amortized-cost), mảng động (@thm:amz-dynamic-array) và chi phí kỳ vọng (@sec:amz-expected). Từ Chương 2, bạn cần đống nhị phân (@def:srt-heap, @alg:srt-sift-down) và chi phí kỳ vọng của sắp xếp nhanh (@thm:srt-quicksort-expected). Từ D1, bạn cần [[rooted-tree|cây có gốc]] và cây nhị phân (@prop:tree-binary-count, @prop:tree-binary-height), thuật toán Dijkstra (@alg:dijkstra), [[fibonacci-number|các số Fibonacci]] với công thức Binet (@thm:binet), [[indicator-variable|biến chỉ thị]] và tính tuyến tính của kỳ vọng (@thm:linearity-expectation-finite). Số học theo môđun một số nguyên tố $p$ được dùng trong @sec:dst-chaining: mỗi $a \not\equiv 0$ có một nghịch đảo theo môđun $p$.
