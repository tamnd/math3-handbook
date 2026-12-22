---
title: "Bốn bit qua một đường dây có nhiễu"
source: content/D5-coding-theory/01-codes-channel/01-chan-opening.md
source_hash: "7c806b85"
translator: agent
reviewed_by: ""
---

Một thông điệp do máy tính gửi đi là một [[word|từ]] (@def:word) trên một bảng chữ cái: một danh sách các ký hiệu, mỗi ký hiệu lấy từ một tập hữu hạn $A$. Phần lớn thời gian $A$ là $\{0, 1\}$, và các từ là các xâu bit. Một đường dây, một đường truyền vô tuyến hay một ổ đĩa có thể giao một bit đã bị lật, hoặc yếu đến mức bên nhận không đọc được. Lý thuyết mã thêm vào từ một phần dư thừa có tính toán trước khi gửi, để bên nhận có thể tìm ra và sửa lại chỗ hỏng.

Ta muốn gửi 4 bit $d_1 d_2 d_3 d_4$ qua một đường dây lật nhiều nhất một bit trong những gì ta gửi. Ta nên gửi những từ nào để bên nhận luôn khôi phục được dữ liệu, và các từ đó có thể ngắn đến đâu?

## Gửi mỗi bit ba lần

Cách thứ nhất gửi mỗi bit ba lần, nên 4 bit trở thành 12 bit. Trong mỗi nhóm ba bit, bên nhận bỏ phiếu theo đa số. Một lần lật làm đổi một phiếu trong một nhóm, và nhóm đó vẫn còn hai phiếu đúng. Các từ $000$ và $111$ tạo thành mã lặp độ dài 3. Nó gửi 1 bit dữ liệu trong 3 bit, nên tốc độ của nó là $1/3$.

Phép bỏ phiếu theo đa số so sánh nhóm nhận được, chẳng hạn $010$, với các từ được phép $000$ và $111$. Nhóm này khác $000$ ở một vị trí và khác $111$ ở hai vị trí, nên bên nhận chọn $000$, từ được phép gần nhất. Mọi bộ giải mã của chương này đều làm việc như vậy.

## Mã Hamming của A1

A1 đã xây dựng một cách tốt hơn trong Mục 4.7. Nó đặt 4 bit dữ liệu vào các vị trí 3, 5, 6 và 7 của một từ gồm 7 bit, và điền các bit kiểm tra vào các vị trí 1, 2 và 4 (@alg:hamming). 16 từ mà nó có thể gửi là không gian null của ma trận $H$ cỡ $3 \times 7$ trong @eq:hamming-matrix, có cột $j$ là số $j$ viết trong hệ cơ số hai. Khi đường dây lật bit $j$, từ nhận được $r$ có $H r$ bằng cột $j$, tức là số $j$, nên bên nhận biết phải lật lại bit nào. Trong @ex:hamming-run, dữ liệu 1011 trở thành từ 0110011, đường dây lật bit 5, và bên nhận đọc được 5 từ $H r$ rồi lật lại bit 5 (@fig:chan-opening).

Mã này gửi 4 bit dữ liệu trong 7 bit, nên tốc độ của nó là $4/7$, tốt hơn nhiều so với $1/3$. Dưới đây là 16 từ của nó, theo thứ tự của các từ dữ liệu 0000, 0001, ..., 1111:
$$ \begin{array}{cccccccc} 0000000 & 1101001 & 0101010 & 1000011 & 1001100 & 0100101 & 1100110 & 0001111 \\ 1110000 & 0011001 & 1011010 & 0110011 & 0111100 & 1010101 & 0010110 & 1111111 \end{array} $$
Ngoài $0000000$ và $1111111$, có bảy từ chứa ba chữ số 1 và bảy từ chứa bốn chữ số 1. Hai từ khác nhau bất kỳ khác nhau ở ít nhất ba vị trí. A1 để sự kiện này làm bài tập, và @sec:chan-codes chỉ ra rằng đó đúng là điều cần có để sửa một lỗi.

## Có thể làm với 6 bit không?

Giả sử 16 từ độ dài 6 làm được việc đó. Nếu hai từ $u$ và $v$ khác nhau ở một vị trí, bên nhận được $u$ không thể biết $u$ đã được gửi, hay $v$ đã được gửi và một bit bị lật. Nếu chúng khác nhau ở hai vị trí, hãy lật một trong hai vị trí đó trong $u$ và vị trí kia trong $v$: cả hai cho cùng một từ, và một lần nữa bên nhận không thể quyết định. Vậy hai từ bất kỳ trong 16 từ phải khác nhau ở ít nhất ba vị trí.

Hàm `MaxCode` của gói `examples/D5/channel` tìm tập lớn nhất gồm các từ nhị phân độ dài $n$ trong đó hai từ bất kỳ khác nhau ở ít nhất $d$ vị trí. Nó có thể giả sử rằng $00 \cdots 0$ thuộc tập đó, vì lật cùng các vị trí trong mọi từ không làm đổi những chỗ mà hai từ khác nhau. Nó thử các từ khác theo thứ tự tăng và bỏ một nhánh khi các từ còn lại không thể vượt qua tập tốt nhất đã có. Với $n = 6$ và $d = 3$, nó tìm được 8 từ, chẳng hạn 000000, 010101, 100110, 110011, 111000, 101101, 011110 và 001011. Đây là các từ của mã Hamming tận cùng bằng 0, sau khi bỏ bit cuối. Không có tập nào gồm 9 từ, nên không có tập nào gồm 16 từ. Cũng phép tìm kiếm đó cho 2, 2, 4, 8 và 16 từ với $n = 3, 4, 5, 6, 7$. Vậy 7 bit là độ dài nhỏ nhất mang được 4 bit qua một lần lật, và mã Hamming đạt được độ dài đó.

Thời gian tìm kiếm tăng nhanh theo $n$, và với $n = 30$ không máy tính nào làm xong được. @sec:chan-codes thay phép tìm kiếm bằng một phép đếm: mỗi từ trong 16 từ cần một tập riêng gồm 7 từ cách nó không quá một lần lật, và $16 \cdot 7 = 112$ lớn hơn số $2^6 = 64$ từ độ dài 6. Đây là ví dụ đầu tiên về cách làm của mọi chương trong sách này. Một chương trình giải quyết một trường hợp nhỏ bằng tìm kiếm, một định lý giải quyết mọi trường hợp, và ta so sánh hai kết quả.

## Từ trên các bảng chữ cái khác

Một mã cũng có thể dùng bốn chữ cái $A, C, G, T$ của DNA, 256 giá trị của một byte, hoặc $q$ phần tử của một trường hữu hạn $\mathbb{F}_q$. Các từ độ dài $n$ trên một bảng chữ cái $A$ gồm $q$ chữ cái tạo thành $A^n$, có $q^n$ phần tử. Trong các Chương 2 đến 13, bảng chữ cái là một trường hữu hạn, để ta có thể cộng các từ và nhân chúng với các vô hướng. Trong chương này, phần lớn kết quả đúng trên mọi bảng chữ cái, và ta nói rõ khi cần một trường.

::: check chk:chan-opening
1. Bên nhận của mã lặp độ dài 3 nhận được 12 bit $110\,000\,101\,111$. Nó trả về 4 bit dữ liệu nào?
2. Tìm hai từ của mã Hamming khác nhau ở đúng ba vị trí, và hai từ khác nhau ở đúng bốn vị trí.
3. Vì sao phép tìm kiếm của `MaxCode` có thể giả sử rằng $000000$ là một trong các từ?
:::
