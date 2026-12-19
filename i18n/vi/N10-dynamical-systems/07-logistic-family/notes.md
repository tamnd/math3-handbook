---
title: Ghi chú
source: content/N10-dynamical-systems/07-logistic-family/notes.md
source_hash: "c8bd1820"
translator: agent
reviewed_by: ""
---

## Lịch sử

Ánh xạ logistic đi vào sinh học như một mô hình của các quần thể sinh sản theo mùa. Bài tổng quan năm 1976 của May [@may1976] cho các nhà sinh thái học thấy rằng mô hình đơn giản nhất như vậy có các chu trình với mọi chu kỳ và các quỹ đạo không có chu kỳ nào, và ông đề nghị dạy phần toán học này từ sớm. Biểu đồ rẽ nhánh của @fig:logi-opening trở thành một trong những hình ảnh nổi tiếng nhất của lĩnh vực này.

Sharkovskii công bố định lý của ông năm 1964, bằng tiếng Nga, trên một tạp chí Ukraina [@sharkovskii1964], và nó ít được biết đến bên ngoài Liên Xô trong một thập kỷ. Li và Yorke tìm ra trường hợp chu kỳ ba một cách độc lập [@li1975], cùng với các tập xáo trộn, và tiêu đề bài báo của họ đã cho từ hỗn loạn cách dùng toán học của nó. Chứng minh bằng các vòng khoảng, mà bản phác thảo của @sec:logi-sharkovskii đi theo, là của Štefan.

Metropolis, Stein và Stein [@metropolis1973] tính các tham số siêu ổn định của một số họ có một cực đại và phát hiện rằng các từ của các chu trình của chúng xuất hiện theo cùng một thứ tự trong mỗi họ. Singer [@singer1978] chứng minh rằng một đạo hàm Schwarz âm cho phép nhiều nhất một chu trình hút với mỗi điểm tới hạn, điều này giải thích vì sao máy tính tìm thấy một tập hút tại mỗi tham số. Milnor và Thurston viết lý thuyết nhào trộn của họ trong một bản thảo năm 1977, công bố năm 1988 [@milnor1988], cùng với tính đơn điệu của dãy nhào trộn cho họ logistic.

Feigenbaum tìm ra hằng số $\delta$ năm 1975 bằng một máy tính bỏ túi lập trình được, trước hết cho họ logistic rồi cho $\mu \sin(\pi x)$, và ông giải thích tính phổ quát bằng toán tử tái chuẩn hóa [@feigenbaum1978]. Coullet và Tresser tìm ra cùng lời giải thích đó một cách độc lập. Lanford chứng minh sự tồn tại của điểm bất động và tính hyperbolic của nó bằng máy tính [@lanford1982]. Chuyên khảo của de Melo và van Strien [@demelo1993] tập hợp lý thuyết thực của các ánh xạ đơn đỉnh cho tới đầu những năm 1990.

## Đi tiếp

Chương 5 nghiên cứu phép lật và rẽ nhánh yên-nút trong các họ một tham số tổng quát, điều này giải thích sự ra đời của các chu trình của @sec:logi-period-doubling và của cửa sổ chu kỳ ba. Với $\mu > 4$ các điểm ở lại trong $[0, 1]$ tạo thành một tập Cantor, trên đó ánh xạ logistic liên hợp với phép dịch trên hai ký hiệu, và Chương 8 phát triển các công cụ cho điều này. Chương 10 đo sự hỗn loạn của họ logistic bằng entropy tô pô và số mũ Lyapunov của nó, và gặp các tham số có một độ đo bất biến liên tục tuyệt đối. Tập sách về sinh học toán học dùng ánh xạ logistic và các ánh xạ họ hàng của nó làm mô hình cho các quần thể có các thế hệ tách biệt.

## Sách khác

[@devaney2003] trình bày họ logistic, định lý Sharkovskii, đạo hàm Schwarz và nhào trộn ở mức của chương này, với nhiều hình vẽ. [@strogatz2018, Chapter 10] giới thiệu ánh xạ logistic, hiện tượng nhân đôi chu kỳ và các hằng số Feigenbaum qua các thí nghiệm số, với phép tái chuẩn hóa được giải thích bằng một phép tính. [@demelo1993] là tài liệu tham khảo cho lý thuyết các ánh xạ đơn đỉnh: lý thuyết nhào trộn, định lý Singer, việc không có khoảng lang thang và phép tái chuẩn hóa.

Mathlib có các điểm tuần hoàn của một ánh xạ dưới tên `Function.IsPeriodicPt` và chu kỳ nhỏ nhất dưới tên `Function.minimalPeriod`, bằng $0$ với một điểm không tuần hoàn [@mathlib2026]. `Function.IsPeriodicPt.minimalPeriod_dvd` nói rằng mọi chu kỳ là bội của chu kỳ nhỏ nhất, như trong @lem:orb-prime-period. `Function.minimalPeriod_eq_prime` nói rằng một điểm không phải là điểm bất động và quay lại sau một số nguyên tố $p$ bước thì có chu kỳ nhỏ nhất $p$. @exr:logi-lean dùng nó. Các khoảng trong chứng minh của @thm:logi-period-three đến từ `intermediate_value_Icc`. Định lý Sharkovskii, định lý Singer và các hằng số Feigenbaum không có trong Mathlib.
