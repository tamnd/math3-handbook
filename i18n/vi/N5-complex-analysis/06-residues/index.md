---
title: Định lý thặng dư và tích phân thực
source: content/N5-complex-analysis/06-residues/index.md
source_hash: "2e4c721c"
translator: agent
reviewed_by: ""
---

Gần một điểm bất thường cô lập, một hàm chỉnh hình có một chuỗi Laurent, và tích phân của hàm trên một đường tròn nhỏ quanh điểm đó chỉ giữ lại một hệ số của chuỗi, hệ số của $1/(z - a)$. Số này là thặng dư. Định lý thặng dư nói rằng tích phân dọc một đường cong đóng bằng $2\pi i$ nhân với tổng các thặng dư bên trong, mỗi thặng dư được đếm với chỉ số của đường cong. Như vậy một tích phân trở thành một tổng của vài số được tìm bằng đại số.

Định lý là một công cụ cho các tích phân thực và các tổng mà các phương pháp của N1 không với tới được. @fig:res-opening cho thấy ví dụ đầu tiên. Tích phân của $1/(1 + x^4)$ trên đường thẳng thực được khép lại bằng một nửa đường tròn lớn, nửa đường tròn này chứa hai trong bốn cực điểm. Tích phân trên nửa đường tròn dần tới $0$, và hai thặng dư cho ra $\pi/\sqrt2$.

::: figure fig:res-opening {fig=n5-res-opening width=0.55}
Đường cong đóng gồm $[-R, R]$ tiếp theo là nửa trên của $C(0, R)$, ở đây với $R = 2$, và bốn cực điểm $e^{i\pi(2k+1)/4}$ của $\frac{1}{1 + z^4}$. Các cực điểm $e^{i\pi/4}$ và $e^{3i\pi/4}$ nằm bên trong, và các thặng dư của chúng là $-\frac14 e^{i\pi/4}$ và $-\frac14 e^{3i\pi/4}$. Tổng của chúng, nhân với $2\pi i$, là $\frac{\pi}{\sqrt2} \approx 2.2214$, tích phân của $\frac{1}{1 + x^4}$ trên $\mathbb{R}$.
:::

Trước hết chương định nghĩa thặng dư và đưa ra các quy tắc tính chúng tại các cực điểm. Sau đó nó chứng minh định lý thặng dư từ dạng tổng quát của định lý Cauchy trong Chương 3. Mỗi mục tiếp theo xử lý một loại tích phân thực với một loại đường cong đóng. Một chu kỳ đầy đủ của một hàm lượng giác đi với đường tròn đơn vị, và các hàm hữu tỉ đi với các nửa đường tròn. Các tích phân Fourier dùng bổ đề Jordan và các đường cong có vết lõm, còn các lũy thừa và lôgarit dùng chu tuyến lỗ khóa. Tiếp theo, một hàm có cực điểm tại mọi số nguyên biến tổng của các chuỗi thành các thặng dư, và cho ra $\sum 1/n^2 = \pi^2/6$. Mục cuối cùng tính các tích phân Fresnel bằng một hình quạt và giải thích khi nào một phương pháp chu tuyến thất bại.

Chương trình của chương tính các thặng dư bằng công thức hình thang trên một đường tròn nhỏ và kiểm tra mỗi giá trị với một phép cầu phương trực tiếp.

## Mục tiêu

Sau chương này bạn có thể:

- tính thặng dư tại các cực điểm đơn, tại các cực điểm cấp cao hơn và tại vô cùng;
- phát biểu và chứng minh định lý thặng dư, và tính các tích phân dọc đường cong đóng từ các thặng dư;
- tính các tích phân lượng giác, tích phân của hàm hữu tỉ và tích phân Fourier trên đường thẳng, với các ước lượng làm cho các cung phụ triệt tiêu;
- dùng các chu tuyến có vết lõm và chu tuyến lỗ khóa cho các cực điểm trên đường thẳng, cho các lũy thừa và lôgarit;
- tính tổng các chuỗi như $\sum 1/(n^2 + b^2)$ và $\sum 1/n^2$ bằng $\pi \cot \pi z$, và kiểm tra các giá trị bằng số.

## Kiến thức cần có

Từ N1 bạn cần tích phân suy rộng (@def:improper-integral, @prop:improper-comparison), tích phân Gauss (@thm:gaussian-integral) và phân thức đơn giản (@thm:partial-fractions). Từ Chương 3 bạn cần [[contour-integral|tích phân chu tuyến]], [[length-estimate|ước lượng theo độ dài]] (@thm:cint-estimate), [[index-of-curve|chỉ số của đường cong đóng]] (@def:cint-index) và dạng tổng quát của [[cauchy-theorem|định lý Cauchy]] (@thm:cint-general). Từ Chương 2 bạn cần các nhánh của lôgarit và lũy thừa (@def:cps-branch-log, @def:cps-power). Từ Chương 4 bạn cần công thức tích phân (@thm:cif-general-formula), và từ Chương 5 chuỗi Laurent và cực điểm (@thm:laur-laurent, @def:laur-pole, @def:laur-principal-part).
