---
title: Ghi chú
source: content/N6-measure/03-lebesgue-measure/notes.md
source_hash: "5370c816"
translator: agent
reviewed_by: ""
---

## Lịch sử

Camille Jordan đo một tập bị chặn trong mặt phẳng vào năm 1892 bằng các tổng trong và tổng ngoài của hữu hạn hình vuông [@jordan1892]. Đó là thể tích Jordan của N2, và @prop:omeas-jordan chỉ ra rằng độ đo Lebesgue trùng với nó. Các phủ hữu hạn không đo được tập các số hữu tỉ, và Henry Smith đã tìm ra những tập đóng không chứa khoảng nào mà các phủ hữu hạn nhỏ không phủ hết được [@smith1875]. Tập của Georg Cantor năm 1883 [@cantor1883] trở thành ví dụ chuẩn về một tập có độ đo $0$ mà không đếm được.

Émile Borel bước sang các phủ đếm được trong các bài giảng năm 1898 của ông [@borel1898]. Ông gán một độ đo cho các tập nhận được từ các khoảng bằng hợp đếm được và lấy phần bù, tức là các tập Borel, và đòi hỏi độ đo đó cộng tính đếm được. Ông không chứng minh rằng một độ đo như vậy tồn tại. Henri Lebesgue làm điều đó trong luận án năm 1902 của ông [@lebesgue1902]. Ông định nghĩa độ đo ngoài của @def:omeas-lebesgue-outer và một độ đo trong, và gọi một tập bị chặn là đo được khi hai độ đo này bằng nhau, đó là @eq:omeas-lebesgue-original. Giuseppe Vitali chỉ ra năm 1905 rằng có những tập không thỏa điều này [@vitali1905].

Thomas Joannes Stieltjes đưa ra tích phân theo một hàm tăng năm 1894, trong một công trình về liên phân số, và đọc hàm đó như một sự phân bố khối lượng trên một đường thẳng [@stieltjes1894]. Năm 1913 Johann Radon dựng các độ đo trên các tập Borel của $\mathbb{R}^n$ mà những phân bố khối lượng như vậy cho ra, cùng với tích phân theo chúng [@radon1913]. Các độ đo $\mu_F$ của @sec:omeas-stieltjes là ví dụ của cái mà ngày nay gọi là độ đo Radon.

Constantin Carathéodory đưa ra các tiên đề của độ đo ngoài và phép thử của @def:omeas-caratheodory năm 1914 [@caratheodory1914]. Ông muốn có độ dài của các đường cong trong không gian, nơi không có độ đo trong, và dựng độ đo tuyến tính của @exr:omeas-caratheodory-linear. Cuốn sách năm 1918 của ông [@caratheodory1918] phát triển độ đo và tích phân từ phép thử này, và nó định ra thứ tự của chương này: độ đo ngoài trước, rồi mới đến các tập đo được.

## Đi tiếp từ đây

Chương 4 nghiên cứu các hàm đo được, và Chương 5 lấy tích phân của chúng theo một độ đo bất kỳ, nên tích phân theo $m$ và theo $\mu_F$ có ngay cùng lúc. Mật độ của một độ đo, như với hàm $F$ của @fig:omeas-stieltjes, trở thành đạo hàm Radon-Nikodym của Chương 9 và 10. Các chương này cũng tách một độ đo $\mu_F$ thành các nguyên tử của nó, phần có mật độ và phần giống độ đo Cantor. Chương 7 dựng các độ đo tích và chỉ ra rằng $m_n$ là tích của $n$ bản sao của $m$, còn Chương 11 chứng minh rằng một ánh xạ tuyến tính $T$ nhân độ đo Lebesgue với $|\det T|$. Chương 13 áp dụng phép thử của Carathéodory cho các phủ của @exr:omeas-caratheodory-linear với các lũy thừa của đường kính, từ đó có các độ đo Hausdorff. Về xác suất, @sec:omeas-link-p1 cho P1 và các tập xác suất về sau luật đều và các phân phối trên đường thẳng của chúng.

## Sách khác

[@folland1999, Chapter 1] theo thứ tự của chương này. Sách đi từ độ đo ngoài và phép thử của Carathéodory tới tiền độ đo, cách mở rộng chúng và các độ đo Lebesgue-Stieltjes. [@steinshakarchi2005, Chapter 1] dựng độ đo Lebesgue trên $\mathbb{R}^n$ trực tiếp từ độ đo ngoài của các khối lập phương. [@steinshakarchi2005, Chapter 6] trình bày phép thử trừu tượng của Carathéodory, các độ đo ngoài mêtric và định lý mở rộng. [@tao2011, Chapter 1] bắt đầu từ độ đo sơ cấp và độ đo Jordan, như trong @sec:omeas-rn, rồi đi tới độ đo Lebesgue qua độ đo ngoài.

Trong Mathlib, một độ đo ngoài là `MeasureTheory.OuterMeasure`, các tập đo được của nó là `MeasureTheory.OuterMeasure.caratheodory`, và `MeasureTheory.OuterMeasure.toMeasure` là @thm:omeas-caratheodory. Độ đo Lebesgue trên $\mathbb{R}$ là `volume`, với `Real.volume_Icc` cho các khoảng, và `StieltjesFunction.measure` là độ đo $\mu_F$ [@mathlib2026].
