---
title: "Ghi chú"
source: content/D9-boolean-functions/04-noise-stability/notes.md
source_hash: "4c4dbc79"
translator: agent
reviewed_by: ""
---

## Lịch sử

Condorcet mô tả vòng quẩn của ba kết quả theo cặp trong bài tiểu luận năm 1785 của ông về các quyết định theo đa số, như [@odonnell2014, Section 2.5] cho biết. Arrow chứng minh định lý của ông năm 1950 [@arrow1950], với điều kiện thêm rằng mỗi quy tắc là hàm tăng. Theo phần ghi chú của Chương 2 trong sách đó, chứng minh đầu tiên của ông có một lỗi nhỏ, và phiên bản không có điều kiện thêm xuất hiện năm 1963. Arrow nhận giải Nobel kinh tế năm 1972 cho công trình này, như phần ghi chú đó cũng nói.

Năm 1952, May đặc trưng hóa hàm đa số của hai ứng viên bằng các điều kiện thuộc loại này [@may1952]. Quy tắc đối xử với tất cả những người bỏ phiếu như nhau, đối xử với hai ứng viên như nhau, và phản ứng đúng cách khi một ứng viên có thêm phiếu. Tập sách này không chứng minh định lý May. Số $0.9123$ của @cor:nstb-guilbaud bắt nguồn từ công trình của Guilbaud năm 1952 [@guilbaud1952]. Theo phần ghi chú của [@odonnell2014], ông phát biểu số này trong một chú thích cuối trang mà không chứng minh, và chứng minh được công bố đầu tiên có lẽ là của Garman và Kamien năm 1968. Phần ghi chú đó cũng cho rằng giả thiết văn hóa vô tư là của hai ông.

Sheppard tìm ra công thức của @lem:nstb-sheppard năm 1899 [@sheppard1899]. Năm 2002, Kalai nhận thấy rằng một độ ổn định với nhiễu cho xác suất của một kết quả hợp lý [@kalai2002]. Ông cũng đưa ra chứng minh định lý Arrow trong @sec:nstb-arrow và cận của @prop:nstb-robust. Năm 1999, Benjamini, Kalai và Schramm đưa ra các dãy nhạy với nhiễu, để nghiên cứu các biến cố băng qua trong mô hình thấm [@benjaminikalaischramm1999]. Trong cùng bài báo đó, họ hỏi liệu hàm đa số có phải là nửa không gian kém ổn định nhất không, đó là câu hỏi của @rem:nstb-least-stable. Peres chứng minh @thm:nstb-peres cho mọi nửa không gian năm 1999, theo [@odonnell2014, Section 5.5]. Bài báo của ông xuất hiện trên arXiv năm 2004 và được in năm 2021 [@peres2021]. Bản thân toán tử nhiễu có từ trước đó. Theo phần ghi chú của Chương 2 trong [@odonnell2014], Bonami đưa ra nó năm 1970, và Beckner tìm lại nó năm 1975.

## Đi tiếp từ đây

Chương 5 dùng cuộc bầu cử của @sec:nstb-condorcet làm một phép thử hàm độc tài, với ba câu hỏi tới $f$, và dùng @thm:nstb-kalai cho xác suất để phép thử chấp nhận. Chương 6 chứng minh bất đẳng thức siêu co cho $T_\rho$, và cùng với nó là định lý Friedgut-Kalai-Naor. Cùng với @prop:nstb-robust, định lý này cho thấy một quy tắc có ít vòng quẩn thì gần một hàm độc tài hoặc một hàm phản độc tài. Chương 10 chứng minh rằng hàm đa số là quy tắc ổn định nhất trong các quy tắc công bằng mà tất cả những người bỏ phiếu đều có độ ảnh hưởng nhỏ. Một hệ quả là, trong các quy tắc như vậy, ở giới hạn, hàm đa số có xác suất lớn nhất cho một kết quả hợp lý, với số Guilbaud. Độ nhạy với nhiễu của các biến cố băng qua trong mô hình thấm là một chủ đề của tập P10.

## Sách khác

[@odonnell2014] bàn về độ ổn định với nhiễu trong các Mục 2.4 và 2.5 của sách, và về định lý Arrow trong Mục 2.5. Các Mục 5.2 đến 5.5 của sách đó bàn về hàm đa số và định lý Peres. Ở đó, Định lý 5.35 là một dạng tổng quát của định lý Peres cho các lớp hàm, và Nhận xét 5.36 nói về hằng số của nó. [@garbansteif2014] nghiên cứu độ nhạy với nhiễu và độ ổn định với nhiễu với mô hình thấm là ví dụ chính. Cả hai cuốn sách đều có miễn phí trên arXiv.

Mathlib có phân phối chuẩn trên đường thẳng, `ProbabilityTheory.gaussianReal`, và phân phối chuẩn tắc trên một không gian có tích trong, `ProbabilityTheory.stdGaussian`. Nó có định lý giới hạn trung tâm trên đường thẳng, `ProbabilityTheory.tendstoInDistribution_inv_sqrt_mul_sum_sub`, và định lý Cramér-Wold, `tendstoInDistribution_iff_tendstoInDistribution_inner`, dẫn từ đường thẳng sang mặt phẳng. Nó có đạo hàm của hàm arcsin, `Real.hasDerivAt_arcsin` [@mathlib2026]. Toán tử nhiễu, công thức Kalai, định lý Arrow và định lý Peres không có trong Mathlib.
