---
title: "Những thang đo theo phép nhân: đêxiben, độ pH và độ lớn động đất"
source: content/S18-exponentials-and-logarithms/11-log-scales/index.md
source_hash: "16da8a8b"
translator: agent
reviewed_by: ""
---

Âm thanh nhỏ nhất mà tai của một người trẻ có thể nghe được mang khoảng $10^{-12}$ oát qua mỗi mét vuông. Một động cơ phản lực cách 30 m mang khoảng 10 oát qua mỗi mét vuông. Số thứ hai gấp mười triệu triệu lần số thứ nhất. Thế nhưng tai nghe được cả hai âm thanh, và không ai nói “máy bay phản lực to gấp mười triệu triệu lần”. Người ta nói rằng máy bay phản lực có khoảng 130 đêxiben và một tiếng thì thầm có khoảng 30. @fig:lsc-opening cho thấy các âm thanh của đời sống hằng ngày trên thang này.

::: figure fig:lsc-opening {fig=s18-lsc-opening width=1}
Một bậc thang âm thanh. Phía trên đường thẳng là mức âm tính bằng đêxiben. Phía dưới là cường độ tính bằng oát trên mét vuông. Mỗi bước 10 dB nhân cường độ với 10, nên 130 dB của máy bay phản lực có cường độ gấp $10^{13}$ lần cường độ ở ngưỡng nghe.
:::

Vì sao các số từ 0 đến 130 mô tả được một khoảng trải dài 13 lũy thừa của 10? Câu trả lời là [[common-logarithm|lôgarit thập phân]]. Đêxiben đếm số thừa số 10 trong một tỉ số, và thang đo độ axit, độ lớn của một trận động đất và cấp sao của một ngôi sao cũng vậy. Trong mỗi thang này, cộng thêm một số cố định là nhân đại lượng với một hệ số cố định. Trong chương này ta nghiên cứu những thang đo theo phép nhân đó. Ta đọc chúng, tính toán với chúng, và tìm hiểu những lỗi mà người ta mắc phải khi quên rằng thang đo là thang lôgarit.

::: note {for=teachers}
@sec:lsc-orders định nghĩa bậc độ lớn và thang lôgarit, và chứng minh rằng điểm giữa của hai số trên một thang lôgarit là trung bình nhân của chúng. @sec:lsc-decibels, @sec:lsc-ph và @sec:lsc-earthquakes trình bày ba thang đo với dữ liệu thật. Mỗi mục dùng các quy tắc lôgarit của Chương 8 theo cùng một cách, nên học sinh có thể so sánh chúng. @sec:lsc-stars-music thêm cấp sao của các ngôi sao, nơi thang đo chạy ngược, và các nửa cung của âm nhạc, nơi cơ số là 2. Hãy dành một tiết học cho mỗi mục. Một ứng dụng đo âm thanh trên điện thoại, hoặc một bộ giấy thử pH, là hoạt động tốt cho lớp học.
:::

## Mục tiêu

Sau chương này bạn có thể:

1. tìm bậc độ lớn của một số, và đặt các số lên một thang lôgarit;
2. đổi một tỉ số công suất sang đêxiben và ngược lại, và tìm mức âm của hai nguồn cùng phát;
3. tính độ pH của một dung dịch từ nồng độ ion hiđrô của nó, và ngược lại;
4. so sánh hai trận động đất theo biên độ và theo năng lượng của sóng;
5. so sánh độ sáng của hai ngôi sao từ cấp sao của chúng, và đếm số nửa cung giữa hai nốt nhạc.

## Kiến thức cần có

Từ Chương 7 bạn cần [[common-logarithm|lôgarit thập phân]]: $\log x = \log_{10} x$ là số mũ $y$ với $10^y = x$. Ngoài ra $10^{\log x} = x$ và $\log 10^y = y$ (@prop:logd-cancel), và [[log-function|hàm số lôgarit]] đồng biến (@thm:logd-inverse). Từ Chương 8 bạn cần [[laws-of-logarithms|các quy tắc lôgarit]], đặc biệt là $\log(xy) = \log x + \log y$, $\log \frac{x}{y} = \log x - \log y$ và $\log x^r = r \log x$, và [[change-of-base|đổi cơ số]] cho $\log_2$. Bạn cũng cần [[scientific-notation|ký hiệu khoa học]], chẳng hạn $3.2 \cdot 10^5$, từ S15.
