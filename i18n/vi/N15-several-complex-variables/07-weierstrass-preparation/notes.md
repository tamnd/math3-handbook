---
title: "Ghi chú"
source: content/N15-several-complex-variables/07-weierstrass-preparation/notes.md
source_hash: "c0bf1717"
translator: agent
reviewed_by: ""
---

## Lịch sử

Weierstrass gọi định lý chuẩn bị là “Vorbereitungssatz”. Định lý này mở đầu một bài báo về các hàm nhiều biến trong tập hai của bộ tác phẩm của ông [@weierstrass1895]. Một chú thích cuối trang ở đó nói rằng ông đã nhiều lần trình bày định lý này trong các bài giảng ở đại học kể từ năm 1860. Chứng minh của ông dùng đạo hàm lôgarit và các tổng lũy thừa của các không điểm, giống như chứng minh của ta.

Puiseux nghiên cứu các nghiệm của một phương trình đại số $f(u, z) = 0$ ở gần một điểm mà tại đó một số nghiệm trở nên bằng nhau. Ông chỉ ra rằng các nghiệm tạo thành các hệ sao cho trong mỗi hệ, khi $z$ đi một vòng, mỗi nghiệm chuyển thành nghiệm kế tiếp, và rằng các nghiệm là các chuỗi hội tụ theo các lũy thừa với số mũ phân số [@puiseux1850]. Chứng minh của ta cho @thm:wprp-puiseux đi theo con đường này.

Rückert dùng đại số của vành các mầm. Năm 1933, ông chứng minh rằng nếu một mầm bằng $0$ trên các không điểm chung của một iđêan, thì một lũy thừa của mầm đó thuộc iđêan [@ruckert1933]. Noguchi viết rằng lúc đầu người ta không thấy tầm quan trọng của bài báo này, và rằng về sau các ý tưởng của bài báo trở thành cơ sở cho lý thuyết các không gian có điểm kỳ dị và lý thuyết các bó mạch lạc [@noguchi2018]. Ta chứng minh định lý Rückert trong Chương 8.

## Đi tiếp từ đây

Chương 8 nghiên cứu các không điểm chung của một iđêan của $\mathcal{O}_n$. Chương đó xuất phát từ @thm:wprp-noether, và dùng @prop:wprp-coprime để đi từ một điểm sang các điểm ở gần. Chương 9 dùng @thm:wprp-division và @lem:wprp-hensel để chứng minh rằng các quan hệ giữa các hàm chỉnh hình có hữu hạn phần tử sinh, ở gần một điểm chứ không chỉ tại điểm đó. Các cận trong @thm:wprp-bounds trở lại trong Chương 10, nơi các lát cắt của một bó trên một tập lớn hơn là các giới hạn, và trong chương cuối.

## Sách khác

Hörmander trình bày lý thuyết địa phương trong chương thứ sáu của cuốn sách của ông [@hormander1990], còn Gunning và Rossi trình bày lý thuyết này trong chương thứ hai của cuốn sách của họ [@gunningrossi2009]. Grauert và Remmert có một chương về lý thuyết Weierstrass địa phương trong cuốn sách của họ về các bó mạch lạc [@grauertremmert1984].

## Lean

Mathlib có dạng hình thức của hai định lý trong chương này, cho một biến trên một vành địa phương đầy đủ [@mathlib2026]. Một phép chia các chuỗi hình thức là `PowerSeries.IsWeierstrassDivisionAt`, và sự tồn tại của phép chia đó là `PowerSeries.exists_isWeierstrassDivision`. Một sự phân tích theo định lý chuẩn bị là `PowerSeries.IsWeierstrassFactorization`. Biệt thức là `Polynomial.discr`, và các chuỗi hình thức nhiều biến là `MvPowerSeries`. Nếu lấy vành $\mathbb{C}[[z_1, \dots, z_{n - 1}]]$ làm vành hệ số, thì đây là các khẳng định về $\hat{\mathcal{O}}_n$. Ở đó không có các dạng hội tụ kèm theo cận, các môđun đóng và các chuỗi Puiseux hội tụ.
