---
title: "Ghi chú"
source: content/N15-several-complex-variables/08-analytic-sets/notes.md
source_hash: "1e3473c3"
translator: agent
reviewed_by: ""
---

## Lịch sử

Rückert chứng minh @thm:aset-nullstellensatz vào năm 1933, bằng đại số của vành các mầm [@ruckert1933]. Chow công bố định lý của ông về các tập giải tích compact trong không gian xạ ảnh vào năm 1949 [@chow1949].

Remmert và Stein hỏi khi nào bao đóng của một tập giải tích là giải tích. Bài báo năm 1953 của họ về các kỳ dị cốt yếu của các tập giải tích có định lý thác triển mà ta phát biểu trong @sec:aset-remmert [@remmertstein1953]. Bài báo năm 1957 của Remmert về các ánh xạ chỉnh hình có định lý về các ảnh qua ánh xạ riêng [@remmert1957].

Năm 1971, Zariski hỏi liệu hai mầm rút gọn của siêu mặt có cùng số bội hay không nếu một phép đồng phôi của không gian xung quanh biến mầm này thành mầm kia [@zariski1971]. Một bản thảo của OpenAI ngày 24 tháng 9 năm 2026 khẳng định câu trả lời là phủ định, với các số bội $2$ và $3$ trong $\mathbb{C}^N$ với một $N$ nào đó chia hết cho $8$ [@openai2026multtwo]. Một bản thảo thứ hai ngày 27 tháng 9 năm 2026 khẳng định câu trả lời là phủ định trong $\mathbb{C}^4$, với các số bội $4$ và $5$ [@openai2026multfour]. Hai bản thảo này chưa được phản biện, và ta chưa kiểm tra các chứng minh trong đó.

## Đi tiếp từ đây

Chương 9 tìm hữu hạn phần tử sinh của iđêan của một tập, ở gần một điểm chứ không chỉ tại điểm đó. Chương đó dùng các đa thức của @sec:aset-parametrization và các biệt thức của chúng. Chương 10 và Chương 12 dùng số chiều và các thành phần bất khả quy.

Theo @thm:aset-chow, các tập giải tích trong không gian xạ ảnh là các đa tạp xạ ảnh của G7. Các phủ của các đường cong trong G6 là trường hợp $d = 1$ của @thm:aset-parametrization. G29 nghiên cứu chính các điểm kỳ dị.

## Sách khác

Chương thứ hai trong cuốn sách của Demailly có tham số hóa địa phương, các định lý của Remmert và Stein, và định lý Chow, cho cả các không gian phức [@demailly2012]. Gunning và Rossi trình bày các tập giải tích trong một số chương của cuốn sách của họ [@gunningrossi2009]. Grauert và Remmert xuất phát từ các ánh xạ chỉnh hình hữu hạn [@grauertremmert1984].

## Lean

Mathlib có phần đại số liên quan đến chương này [@mathlib2026]. Chiều của một vành là `ringKrullDim`. Kết thức và biệt thức là `Polynomial.resultant` và `Polynomial.discr`, còn các ánh xạ phủ là `IsCoveringMap`. Đối với các đa thức, định lý về iđêan và tập không điểm là `MvPolynomial.vanishingIdeal_zeroLocus_eq_radical`. Theo như ta biết, ở đó không có dạng nào cho mầm của các hàm chỉnh hình, và không có các tập giải tích.
