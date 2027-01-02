---
title: "Những viên gạch của Lebesgue"
source: content/G27-dimension-and-continua/04-covering-dimension/01-covd-opening.md
source_hash: "4e66722e"
translator: agent
reviewed_by: ""
---

Hãy phủ một hình vuông bởi các tập đóng nhỏ. Khi đó luôn có một điểm nằm trong ba tập trong số đó. Việc đếm các chỗ chồng nhau này là điểm khởi đầu của chiều phủ.

Hãy xếp gạch thành một bức tường, như trong @fig:covd-opening (a). Mỗi hàng lệch nửa viên gạch so với hàng bên dưới. Một điểm ở bên trong một viên gạch nằm trong một viên gạch. Một điểm trên một cạnh nằm trong hai viên gạch, và một góc của một viên gạch ở bên trong bức tường nằm trong ba viên. Không có điểm nào nằm trong bốn viên gạch, vì các góc của một hàng nằm ở giữa các viên gạch của hàng kế tiếp. Trong lưới các hình vuông của @fig:covd-opening (b), tại mỗi góc có bốn hình vuông gặp nhau. Việc làm lệch các hàng loại bỏ những điểm như vậy.

Kích thước của các viên gạch không quan trọng. Thu nhỏ bức tường theo một hệ số $\lambda > 0$ thì con số đếm vẫn như cũ. Vậy với mỗi $\varepsilon > 0$, hình vuông có một phủ bởi hữu hạn tập đóng có đường kính nhỏ hơn $\varepsilon$, trong đó không có điểm nào nằm trong quá ba tập. Trên một đường thẳng, các đoạn đóng có độ dài $\varepsilon$ đặt nối tiếp nhau cho một phủ trong đó không có điểm nào nằm trong quá hai tập. Trong không gian, các lớp tường xếp chồng lên nhau cho một phủ trong đó không có điểm nào nằm trong quá bốn viên gạch, khi cứ cách một lớp lại có một lớp được dịch đi một vectơ thích hợp. Một ví dụ là phép dịch một phần tư viên gạch dọc theo các hàng và nửa viên gạch theo phương vuông góc với các hàng. Phép dịch nửa viên gạch chỉ theo một phương thì không đủ. Gói Go `covers` dựng các phủ gạch này trong các chiều từ $1$ đến $4$ và kiểm tra các con số đếm (@exr:covd-grid-compute).

Năm 1911, Lebesgue phát hiện rằng con số đếm này nhận biết được chiều. Bản lược sử của Engelking [@engelking1978, notes to Section 1.1] phát biểu hai phần trong nhận xét của ông cho khối lập phương $[0, 1]^n$:

1. với mỗi $\varepsilon > 0$, khối lập phương có một phủ bởi hữu hạn tập đóng có đường kính nhỏ hơn $\varepsilon$ sao cho không có $n + 2$ tập nào trong số đó có điểm chung;
2. trong mỗi phủ của khối lập phương bởi hữu hạn tập đóng có đường kính nhỏ hơn $1$, có $n + 1$ tập có điểm chung.

Chứng minh của Lebesgue cho phần thứ hai có một lỗ hổng. Brouwer đưa ra một chứng minh năm 1913 [@brouwer1913], và Lebesgue đưa ra một chứng minh năm 1921, như Engelking thuật lại. Hai phần gộp lại cho thấy $[0, 1]^n$ và $[0, 1]^m$ không đồng phôi khi $n \ne m$. Một phép đồng phôi giữa các không gian mêtric compact là liên tục đều, nên nó đưa các tập đóng có đường kính nhỏ thành các tập đóng có đường kính nhỏ.

Câu hỏi của chương này là làm sao đếm các chỗ chồng nhau cho một không gian không có gạch. Ta thay các tập nhỏ bằng các phủ mịn hơn của một phủ mở hữu hạn tùy ý, và hỏi số nhỏ nhất các tập buộc phải gặp nhau tại một điểm. Mục 4.2 làm cho điều này chính xác. Phần thứ nhất trong nhận xét của Lebesgue trở thành $\dim [0, 1]^n \le n$, và Mục 4.7 chứng minh điều đó bằng định lý về tích. Phần thứ hai trở thành $\dim [0, 1]^n \ge n$, và chương về các không gian Euclid chứng minh điều đó.

::: check chk:covd-opening
1. Những điểm nào của bức tường trong @fig:covd-opening (a) nằm trong đúng hai viên gạch?
2. Cắt $[0, 1]$ thành các đoạn đóng $[k/N, (k+1)/N]$ với $k = 0, \dots, N - 1$. Một điểm có thể nằm trong bao nhiêu đoạn như vậy?
3. Cứ cách một hàng, hãy dịch một hàng của lưới trong @fig:covd-opening (b) đi một phần tư cạnh hình vuông thay vì nửa cạnh. Có còn đúng là không có điểm nào nằm trong bốn hình vuông không?
:::
