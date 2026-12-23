---
title: "Ghi chú"
source: content/T5-local-fields/02-completions/notes.md
source_hash: "7145d7b1"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1897, Hensel viết các số thành các chuỗi theo lũy thừa của một số nguyên tố, theo mẫu là khai triển của một hàm tại một điểm [@hensel1897]. Cuốn sách năm 1908 của ông dùng các chuỗi như vậy từ đầu tới cuối [@hensel1908]. Ở đó, các chuỗi có trước, và độ lớn được đọc ra từ các chuỗi. Kürschák đảo ngược thứ tự này [@kurschak1913]. Ông định nghĩa giá trị tuyệt đối trên một trường bất kỳ và bổ sung đầy đủ trường theo giá trị tuyệt đối đó, như Cantor đã làm với các số thực. Chứng minh của @lem:padl-completion đi theo con đường này.

Năm 1907, Hahn nghiên cứu các nhóm có thứ tự mà trong đó tiên đề Archimedes không đúng, và viết các phần tử của chúng thành các tổng trên các tập sắp tốt [@hahn1907]. Các trường trong @exr:lcmp-rational-exponents phát triển từ ý tưởng này.

Vì sao các trường số và các mở rộng hữu hạn của $\mathbb{F}_q(t)$ có một tên chung? Artin và Whaples chứng tỏ rằng công thức tích, cùng với một điều kiện về một chỗ, đặc trưng cho các trường này cùng với các trường hàm trên những trường hằng số khác [@artinwhaples1945]. Trong số đó, các trường toàn cục là những trường mà các bổ sung đầy đủ phi Archimedes có trường thặng dư hữu hạn.

## Đi tiếp từ đây

Chương 3 nâng các phép phân tích thành nhân tử từ trường thặng dư lên $\mathcal{O}_K$, bằng bước chuyển từ $n$ sang $n + 1$ chữ số đã mở đầu chương này. Chương 4 nghiên cứu các nhóm $U_K^{(n)}$ và chứng minh rằng mỗi trường địa phương là một mở rộng hữu hạn của $\mathbb{Q}_p$ hoặc là một trường $\mathbb{F}_q((t))$. T6 xét đồng thời mọi bổ sung đầy đủ $F_v$ của một trường toàn cục.

Trong Mathlib [@mathlib2026], bổ sung đầy đủ của một trường là `UniformSpace.Completion`, và các chuỗi Laurent hình thức là `LaurentSeries`. @thm:lcmp-locally-compact gần với bổ đề `Valued.integer.properSpace_iff_completeSpace_and_isDiscreteValuationRing_integer_and_finite_residueField`, bổ đề này nói về vành các số nguyên. Lớp `IsNonarchimedeanLocalField` là định nghĩa của trường địa phương.

## Sách khác

[@cassels1986, Các chương 2 và 4] trình bày các bổ sung đầy đủ và các chuỗi theo một thứ tự tương tự, với nhiều bài tập. [@serre1979, Các chương I và II] bắt đầu từ các vành định giá rời rạc, ngắn gọn và đầy đủ. [@neukirch1999, Chương II] nói về các bổ sung đầy đủ trong Mục 4 và về các trường địa phương trong Mục 5.
