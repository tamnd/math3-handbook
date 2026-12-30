---
title: "Ghi chú"
source: content/D15-randomized-algorithms/05-random-walks-electrical/notes.md
source_hash: "e6643e26"
translator: agent
reviewed_by: ""
---

## Lịch sử

Kirchhoff viết ra các định luật về dòng điện vào năm 1847, và trong cùng bài báo đó ông đếm các cây khung của một mạng bằng một định thức [@kirchhoff1847]. Mối liên hệ giữa bước ngẫu nhiên và mạng điện là chủ đề của cuốn sách của Doyle và Snell [@doylesnell1984]. Tetali biểu diễn mỗi thời gian chạm qua các điện trở hiệu dụng [@tetali1991; @lyonsperes2016], và Chandra và các cộng sự dùng đẳng thức thời gian khứ hồi cho thời gian phủ [@chandraetal1996; @lyonsperes2016]. Matthews đưa ra cận của ông vào năm 1988 [@matthews1988; @levin2017], và Schöning trình bày thuật toán của ông tại FOCS năm 1999 [@schoning1999]. Aldous và Broder công bố thuật toán của họ cho các cây khung phân phối đều vào các năm 1990 và 1989 [@aldous1990; @broder1989], và Wilson trình bày thuật toán của ông tại STOC năm 1996 [@wilson1996].

## Các phiên bản chúng tôi đã đọc

- Với [@lyonsperes2016], chúng tôi đọc phiên bản trực tuyến của cuốn sách trên trang web của Lyons. Mục 4.1 của nó có các chồng của @sec:rwg-wilson, và phần Ghi chú cho Chương 4 của nó có chứng minh của @thm:rwg-aldous-broder mà chúng tôi theo, là Hệ quả 4.9. Hệ quả 2.21 của nó có đẳng thức của Chandra và các cộng sự, và Bài tập 2.108 của nó có công thức của Tetali.
- Với [@levin2017], chúng tôi đọc lần xuất bản thứ hai. Chương 11 của nó và phần Ghi chú cho chương đó cho các kết quả về thời gian phủ trong @sec:rwg-known.
- Với [@doylesnell1984], chúng tôi đọc phiên bản arXiv math/0001057.
- Với [@schoning1999], chúng tôi đọc bài báo ở FOCS. Bài báo nêu bước ngẫu nhiên với $3n$ bước và các cơ số của @thm:rwg-schoening.
- Với [@wilson1996], chúng tôi đọc bài báo ở STOC, trong đó thời gian trung bình được phát biểu là thời gian khứ hồi trung bình.
- Với [@openai2026am], chúng tôi đọc bản thảo ngày 23 tháng 9 năm 2026.
- Với [@brightwellwinkler1990] và [@feige1995], chúng tôi chỉ đọc phần tóm tắt.
- Chúng tôi không có được [@tetali1991], [@chandraetal1996], [@matthews1988], [@papadimitriou1991], [@aldous1990], [@broder1989] và [@aleliunas1979]. Chúng tôi trích dẫn chúng về những điều mà [@lyonsperes2016], [@levin2017] và [@schoning1999] nói về chúng.

## Đi tiếp từ đây

Các bước ngẫu nhiên trở lại trong Chương 9, nơi chúng rút các mẫu, và trong Chương 11, chương chặn tốc độ mà chúng quên điểm bắt đầu. Chương 8 sửa các mệnh đề tuyển sai một cách ngẫu nhiên, như bước ngẫu nhiên của Schöning làm. D16 bỏ các đồng xu khỏi bước ngẫu nhiên cho tính liên thông, và D22 nghiên cứu các giá trị riêng của đồ thị và các đồ thị giãn nở.

## Sách khác

Cuốn sách [@levin2017] trình bày thời gian chạm, thời gian khứ hồi và thời gian phủ trong các Chương 9 đến 11, với phương pháp Matthews. [@lyonsperes2016] phát triển các mạng của chương này trên các đồ thị vô hạn, với các rừng khung phân phối đều.

Mathlib có ma trận Laplace của một đồ thị đơn là `SimpleGraph.lapMatrix`, các hành trình trong một đồ thị là `SimpleGraph.Walk`, và các thời điểm dừng là `MeasureTheory.IsStoppingTime`; chúng tôi đã kiểm tra cả ba ở phiên bản được ghim [@mathlib2026]. Chúng tôi không tìm thấy điện trở hiệu dụng, thời gian khứ hồi hay thời gian phủ trong đó. @exr:rwg-lean chứng minh bước tính của @ex:rwg-path bằng `ring`.
