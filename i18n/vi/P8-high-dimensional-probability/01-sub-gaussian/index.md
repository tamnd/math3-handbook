---
title: "Biến dưới Gauss, biến dưới mũ và bất đẳng thức Bernstein"
source: content/P8-high-dimensional-probability/01-sub-gaussian/index.md
source_hash: "9101c1c2"
translator: agent
reviewed_by: ""
---

Một tổng của nhiều biến độc lập thường gần với kỳ vọng của nó. Xác suất để có một độ lệch cỡ $t$ là bao nhiêu? Định lý giới hạn trung tâm cho một giới hạn khi $n \to \infty$ và không cho một cận nào với $n$ cố định. Chương này đưa ra các cận đó, và @fig:sgv-opening vẽ chúng cho số mặt ngửa trong 1000 lần tung một đồng xu.

Câu trả lời phụ thuộc vào đuôi của các số hạng. Có những đuôi giảm như $e^{-t^2}$, chẳng hạn của một biến Gauss hay của một dấu ngẫu nhiên. Có những đuôi chỉ giảm như $e^{-t}$, chẳng hạn của bình phương một biến Gauss. Với mỗi loại trong hai loại này có một chuẩn đo độ lớn của đuôi. Các chuẩn của những biến độc lập cộng với nhau gần giống như các độ dài trong định lý Pythagoras, và đuôi của tổng suy ra từ chuẩn của tổng.

::: figure fig:sgv-opening {fig=p8-sgv-opening width=1.0 panels=2}
Số $H$ các mặt ngửa trong 1000 lần tung một đồng xu cân đối. (a) Phân phối của $H$, với ngưỡng 600 nằm rất xa trong đuôi của nó. (b) Xác suất $\mathbb{P}(H \ge 500 + t)$ trên thang lôgarit. Từ dưới lên trên ở bên phải: đuôi chính xác (chấm), cận Hoeffding $e^{-t^2/500}$ (nét liền) và cận Chebyshev $250/t^2$ (nét đứt).
:::

Hai chuẩn này và các bất đẳng thức của Hoeffding, Khinchin, Bernstein và Bennett được dùng trong mọi chương sau. Nếu theo con đường ngắn nhất đến cột mốc của cuốn sách này thì bây giờ bạn cần các Mục 1.1 đến 1.4 và Mục 1.8, và có thể đọc các mục khác sau.

## Mục tiêu

Sau chương này bạn có thể:

- chuyển qua lại giữa đuôi, mômen và hàm sinh mômen với các hằng số tường minh;
- chặn đuôi và các mômen của một tổng các biến dưới Gauss độc lập;
- chặn một tổng các biến dưới mũ bằng bất đẳng thức Bernstein;
- lựa chọn giữa các cận của Hoeffding, Bernstein và Bennett, và so sánh mỗi cận với đuôi chính xác;
- chặn kỳ vọng của biến lớn nhất trong $N$ biến mà không cần tính độc lập nào;
- tính các đuôi và các chuẩn chính xác bằng một chương trình.

## Kiến thức cần có

Từ P1 bạn cần các bất đẳng thức Markov và Chebyshev (@thm:markov-inequality, @thm:chebyshev-inequality), cận hợp (@thm:union-bound), [[moment-generating-function|hàm sinh mômen]] (@def:mgf, @prop:mgf-normal, @thm:mgf-sum-independent), và các bất đẳng thức của Chernoff và của Hoeffding (@thm:chernoff-bound, @thm:hoeffding). Từ N6 bạn cần định lý hội tụ đơn điệu (@thm:mct-monotone), định lý Tonelli (@thm:fub-tonelli) và các bất đẳng thức của Hölder và của Jensen (@thm:lsp-holder, @prop:lsp-jensen). Từ N1 bạn cần công thức Stirling (@thm:stirling).
