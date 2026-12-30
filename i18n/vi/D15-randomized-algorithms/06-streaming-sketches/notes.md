---
title: "Ghi chú"
source: content/D15-randomized-algorithms/06-streaming-sketches/notes.md
source_hash: "f4e24141"
translator: agent
reviewed_by: ""
---

## Lịch sử

Morris mô tả bộ đếm gần đúng của ông vào năm 1978 [@morris1978]. Flajolet và Martin ước lượng số phần tử phân biệt vào năm 1985 [@flajoletmartin1985]. Họ băm mỗi phần tử và giữ các vị trí của bit một thấp nhất của các giá trị băm. Phép phân tích của họ giả thiết phép băm ngẫu nhiên hoàn toàn, và phiên bản lấy trung bình của họ có sai số chuẩn khoảng $0.78/\sqrt{\ell}$ với $\ell$ bản sao [@flajoletmartin1985, equation (40)].

Misra và Gries công bố bản tóm tắt của họ vào năm 1982 dưới dạng một thuật toán cho các giá trị xuất hiện hơn $N/k$ lần [@misragries1982]. Bộ nhớ của nó tỷ lệ với $k$.

Alon, Matias và Szegedy trình bày bài báo của họ tại STOC năm 1996, và phiên bản tạp chí ra mắt năm 1999 [@alonmatiasszegedy1999]. Bài báo đưa ra bản phác thảo của @thm:skch-ams, dựng các dấu độc lập 4-bộ từ các bộ mã trên $\mathbb{F}_{2^u}$, và chứng minh các cận dưới của @sec:skch-known. Phần mở đầu của họ phát biểu rằng bộ đếm của Morris xấp xỉ $F_1$ với $O(\log\log N)$ bit.

Charikar, Chen và Farach-Colton giới thiệu Count Sketch tại ICALP năm 2002, với các ô và các dấu độc lập từng đôi [@charikarchenfarachcolton2004]. Cormode và Muthukrishnan giới thiệu Count-Min, với $w = \lceil e/\varepsilon \rceil$ và $d = \lceil \ln(1/\delta) \rceil$, tại LATIN năm 2004 [@cormodemuthukrishnan2005]. Bar-Yossef, Jayram, Kumar, Sivakumar và Trevisan đưa ra ba thuật toán cho $F_0$ mà không giả thiết phép băm ngẫu nhiên hoàn toàn [@baryossefetal2002]. Năm 2010, Kane, Nelson và Woodruff đạt tới các cận dưới đã biết về bộ nhớ với một xác suất thất bại hằng số [@kanenelsonwoodruff2010]. Bộ ước lượng bằng lấy mẫu của Chakraborty, Vinodchandran và Meel ra mắt tại ESA năm 2022 [@chakrabortyvinodchandranmeel2022].

## Các phiên bản chúng tôi đã đọc

- Với [@alonmatiasszegedy1999], chúng tôi đọc phiên bản trên trang web của một tác giả. Các Định lý 2.2 và 3.2 và các Mệnh đề 3.1, 3.7 và 3.8 của nó là các kết quả mà chúng tôi trích dẫn.
- Với [@cormodemuthukrishnan2005], chúng tôi đọc phiên bản LATIN 2004. Định lý 1 của nó là cận của @thm:skch-count-min.
- Với [@charikarchenfarachcolton2004], chúng tôi đọc phiên bản ICALP 2002. Bổ đề 4 của nó là cận chặt hơn của @sec:skch-count-min.
- Với [@kanenelsonwoodruff2010] và [@flajoletmartin1985], chúng tôi đọc các bài báo đã công bố.
- Với [@misragries1982], chúng tôi đọc một bản quét của bài báo tạp chí.
- Với [@chakrabortyvinodchandranmeel2022], chúng tôi đọc phiên bản arXiv 2301.10191v2. Nó sửa một lỗi trong chứng minh của Khẳng định 4 của phiên bản ESA, và @exr:skch-cvm theo phiên bản này.
- Chúng tôi không mở [@morris1978] hay [@baryossefetal2002]. Những gì chúng tôi nói về chúng đến từ [@alonmatiasszegedy1999] và từ Hình 1 của [@kanenelsonwoodruff2010].

## Đi tiếp từ đây

Các dấu AMS là một phép chiếu ngẫu nhiên xuống một chiều, và chương về giảm số chiều chiếu xuống nhiều chiều cùng một lúc. Mẹo trung vị của D15, Chương 2 xuất hiện trong mọi định lý của chương này. Bài toán bằng nhau của D15, Chương 4 cho cận dưới của @exr:skch-equality-reduction.

## Sách khác

Chương 1 của [@roughgarden2016] trình bày mô hình luồng dữ liệu, các mômen tần số và bản phác thảo AMS. Sau đó nó chứng minh các cận dưới cho các thuật toán luồng dữ liệu bằng độ phức tạp truyền thông, như trong @sec:skch-known.

Mathlib phát biểu bất đẳng thức Chebyshev là `ProbabilityTheory.meas_ge_le_variance_div_sq` [@mathlib2026]. Các phân phối trên một tập đếm được là `PMF`, và một bước của một xích Markov như bộ đếm Morris là `PMF.bind`. Ở phiên bản được ghim, `PMF.bernoulli` không còn được khuyến nghị, và `ProbabilityTheory.bernoulliMeasure` thay cho nó. @exr:skch-lean dùng `Finset.sum_add_distrib` và `mul_pow`.
