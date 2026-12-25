---
title: "Ghi chú"
source: content/N12-spectral-theory/05-stone-theorem/notes.md
source_hash: "d8f4b7dc"
translator: agent
reviewed_by: ""
---

## Lịch sử

Stone công bố định lý vào năm 1930 [@stone1930] và in chứng minh vào năm 1932 [@stone1932b]. Cuốn sách của ông trong cùng năm phát triển lý thuyết các toán tử tự liên hợp không bị chặn mà phép chứng minh cần đến [@stone1932]. Trong cùng tập của tạp chí Annals, von Neumann chứng tỏ rằng một nhóm unita đo được yếu trên một không gian khả li đã liên tục mạnh, nên tính đo được là đủ cho định lý [@vonneumann1932c]. Định lý Bochner về các hàm xác định dương cũng xuất hiện vào năm 1932 [@bochner1932], và @exr:ston-stone-announcement suy ra định lý Stone từ nó.

Wiener chứng minh định lý về các nguyên tử trong cuốn sách của ông về tích phân Fourier, dưới dạng một phát biểu về phép biến đổi Fourier-Stieltjes của một độ đo [@wiener1933]. Ruelle dùng nó để đặc trưng các trạng thái liên kết và các trạng thái tán xạ bằng chuyển động của chúng, cho các toán tử Hamilton có một tính chất compact thuộc loại trong @exr:ston-ruelle [@ruelle1969]. Amrein và Georgescu đưa ra dạng trung bình theo thời gian cho một toán tử compact $K$ [@amreingeorgescu1973], và Enss biến định lý thành một công cụ của lý thuyết tán xạ, trong chứng minh của ông về tính đầy đủ tiệm cận cho các thế tầm ngắn [@enss1978]. Reed và Simon đặt tên định lý theo bốn tác giả này.

Với các ma trận, công thức tích có từ Lie. Trotter chứng minh nó cho các nửa nhóm co liên tục mạnh trên một không gian Banach mà các toán tử sinh có tổng sinh ra một nửa nhóm [@trotter1959]. Kato sau đó chứng minh phiên bản cho các tổng dạng được phát biểu trong @sec:ston-trotter [@kato1978]. Strang phân tích phép tách đối xứng [@strang1968]. Cooper chứng tỏ rằng mọi nửa nhóm liên tục mạnh gồm các phép đẳng cự là một nhóm unita cộng với các bản sao của phép dịch chuyển của @exr:ston-half-line [@cooper1947].

## Đi tiếp từ đây

Chương 6 dựng các toán tử tự liên hợp từ các dạng và nghiên cứu các nửa nhóm nhiệt $e^{-tA}$, mà @prop:ston-euler và @eq:ston-fractional là các công cụ đầu tiên. Chương 7 chứng minh định lý Kato-Rellich, nhờ đó @thm:ston-trotter áp dụng được cho $-\Delta + V$ với $V$ không bị chặn. Chương 10 dùng nhóm co giãn của @prop:ston-dilation cho định lý virial, và Chương 12 xây dựng lý thuyết tán xạ trên định lý RAGE.

## Sách khác

[@reedsimon1972, Sections VIII.4 and VIII.8] chứng minh định lý Stone bằng các vectơ được làm trơn $\int f(t) U(t) x \, dt$, và chứng minh công thức tích Trotter như trong @thm:ston-trotter. [@reedsimon1979, Section XI.17] mô tả phương pháp của Enss và chứng minh định lý RAGE dưới tên Định lý XI.115. [@teschl2014, Chapter 5] xét định lý Stone, định lý RAGE và công thức Trotter cùng nhau, gần với thứ tự của chương này. [@schmudgen2012, Chapter 6] trình bày các nhóm unita và các nửa nhóm co, cùng với tiêu chuẩn miền bất biến cho các lõi.

Mathlib có hàm mũ `NormedSpace.exp` trong các đại số Banach, và `selfAdjoint.expUnitary` gửi một phần tử tự liên hợp của một C*-đại số tới phần tử unita $e^{ia}$, với luật nhóm `Commute.expUnitary_add` cho các phần tử giao hoán; @exr:ston-exp-unitary dùng cả hai. Những kết quả này chỉ bao gồm các toán tử sinh bị chặn. Mathlib không có các nhóm unita liên tục mạnh với toán tử sinh không bị chặn và không có định lý Stone [@mathlib2026].
