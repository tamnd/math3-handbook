---
title: "Thuật toán tham lam và lập luận trao đổi"
source: content/D12-algorithms/07-greedy/index.md
source_hash: "c2dd8e45"
translator: agent
reviewed_by: ""
---

Một giảng đường nhận mười hai yêu cầu cho một ngày. Mỗi yêu cầu là một khoảng thời gian, và hai yêu cầu chồng lên nhau thì không thể cùng dùng giảng đường. @fig:grd-opening cho thấy mười hai khoảng. Giảng đường nên nhận những yêu cầu nào để nhận được nhiều nhất có thể? Một quy tắc đơn giản đúng: nhận yêu cầu kết thúc sớm nhất, bỏ các yêu cầu chồng lên nó, và lặp lại. Quy tắc này nhận sáu khoảng $2, 4, 6, 8, 10, 12$. Một lần tìm kiếm qua cả $2^{12}$ tập con xác nhận rằng không có bảy khoảng nào đôi một rời nhau, và sáu khoảng này là tập sáu khoảng duy nhất như vậy.

::: figure fig:grd-opening {fig=d12-grd-opening width=0.95}
Mười hai yêu cầu cho một giảng đường, dưới dạng các khoảng thời gian. Quy tắc “nhận yêu cầu kết thúc sớm nhất, và lặp lại” nhận sáu khoảng có màu nhấn. Không có bảy khoảng nào đôi một rời nhau.
:::

Một quy tắc loại này là tham lam. Nó đưa ra từng lựa chọn một, lựa chọn trông tốt nhất ở thời điểm hiện tại, và nó không bao giờ rút lại một lựa chọn. Các quy tắc tham lam nhanh và ngắn, nhưng phần lớn chúng sai với phần lớn các bài toán. Công việc nằm ở chứng minh. Chương này đưa ra hai cách chứng minh một quy tắc tham lam là tối ưu. Trong cách thứ nhất, nghiệm tham lam luôn dẫn trước mọi nghiệm khác, từng bước một. Trong cách thứ hai, một lập luận trao đổi biến một nghiệm tối ưu, mỗi lần một phép đổi chỗ nhỏ, thành nghiệm tham lam mà không làm nó tệ hơn.

Chương áp dụng hai phương pháp này cho bài toán lập lịch, cho các mã Huffman dùng để nén văn bản, và cho cây khung nhỏ nhất, nơi nó thêm thuật toán Borůvka vào các thuật toán Kruskal và Prim. Sau đó chương hỏi tại sao tham lam lại đúng. Câu trả lời cho một họ bài toán lớn là matroid, một hệ tập hợp với một tiên đề trao đổi. Định lý Rado và Edmonds nói rằng tham lam là tối ưu với mọi trọng số khi và chỉ khi hệ là một matroid. Chương kết thúc với các bài toán mà tham lam thất bại, và với các matroid của Mathlib.

Gói Go `examples/D12/greedy` chứa mọi thuật toán của chương, với các phép thử so sánh với vét cạn trên các đầu vào nhỏ.

## Mục tiêu

Học xong chương này, bạn có thể:

- tìm một tập lớn nhất các khoảng rời nhau theo thời điểm kết thúc sớm nhất, và chứng minh nó tối ưu bằng một lập luận luôn dẫn trước;
- chia các khoảng vào số phòng ít nhất bằng độ sâu của chúng, và cực tiểu hóa độ trễ lớn nhất hoặc tổng có trọng số của các thời điểm hoàn thành bằng một lập luận trao đổi;
- mô tả một mã tiền tố bằng một cây nhị phân, phát biểu và chứng minh bất đẳng thức Kraft, và dựng một mã Huffman bằng một đống và chứng minh nó tối ưu;
- phát biểu tính chất lát cắt và tính chất chu trình của cây khung nhỏ nhất, chạy thuật toán Borůvka trong $O(m \log n)$ bước, và chứng minh rằng các trọng số khác nhau cho một cây duy nhất;
- phát biểu các tiên đề của một matroid, cho matroid đồ thị và matroid đều, và chứng minh định lý Rado và Edmonds;
- cho các ví dụ mà một quy tắc tham lam thất bại, và giải bài toán cái túi phân số bằng tham lam.

## Kiến thức cần có

Từ D1, bạn cần [[spanning-tree|cây khung]] (@def:spanning-tree), tính chất lát cắt (@thm:cut-property), thuật toán Kruskal và Prim (@alg:kruskal, @alg:prim, @thm:kruskal-correct), [[rooted-tree|cây có gốc]] (@def:rooted-tree) và tô màu tham lam (@alg:greedy-coloring, @thm:greedy-bound). Từ Chương 1, bạn cần máy RAM theo từ (@def:amz-word-ram). Từ Chương 4, bạn cần hàng đợi ưu tiên (@def:dst-priority-queue, @prop:dst-heap-ops), và từ Chương 5, cấu trúc union-find (@alg:dsu-find, @alg:dsu-union).
