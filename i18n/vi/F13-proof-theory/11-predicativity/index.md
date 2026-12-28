---
title: "Tính vị từ và số thứ tự Γ₀"
source: content/F13-proof-theory/11-predicativity/index.md
source_hash: "33598ff3"
translator: agent
reviewed_by: ""
---

Hai đứa trẻ chơi một trò chơi. Chúng lần lượt nói ra một số, và số ấy phải lớn hơn số vừa rồi. Khi “thêm một” trở nên nhàm chán, một đứa tìm ra một từ mới: một triệu, một triệu triệu. Trò chơi không kết thúc, nhưng cứ hết lần này đến lần khác, các từ lại cạn.

Hãy chơi trò này với các số thứ tự. Các tổng và lũy thừa của $\omega$ dẫn đến mỗi số thứ tự dưới $\varepsilon_0$, nhưng không dẫn đến chính $\varepsilon_0$, vì $\omega^{\varepsilon_0} = \varepsilon_0$. Vậy bạn cần một từ mới, và về sau lại cần một từ nữa, ở mỗi mũi tên thẳng đứng của @fig:pdic-opening.

::: figure fig:pdic-opening {fig=f13-pdic-opening width=0.95}
Hai đường thẳng cho thấy cùng những số thứ tự, không theo tỉ lệ. Một mũi tên đi từ $\alpha$ ở dưới đến $\omega^{\alpha}$ ở trên. Phần lớn các mũi tên nghiêng về bên phải. Các mũi tên thẳng đứng nằm ở những số thứ tự có $\omega^{\alpha} = \alpha$. Đó là $\varepsilon_0, \varepsilon_1, \varepsilon_2$ và cứ thế tiếp tục, và một hàm mới phải liệt kê chúng.
:::

Bây giờ hãy để các hàm tạo ra các từ, và đánh số các hàm bằng những số thứ tự đã có tên. Có một số thứ tự đầu tiên mà không tên nào đạt tới không? Có. Nó được gọi là $\Gamma_0$, và chương này nói về nó.

Luật của trò chơi, chỉ dùng những gì đã có tên, cũng là một luật cho các định nghĩa. Một số nhà toán học đòi hỏi rằng một tập hợp chỉ được định nghĩa bằng những tập hợp đã có trước nó. Những định nghĩa như vậy được gọi là có tính vị từ. Trong thập niên 1960, S. Feferman và K. Schütte, độc lập với nhau, tìm ra rằng $\Gamma_0$ là giới hạn của các thứ tự tốt mà những hệ thuộc loại này có thể biện minh. Và cũng số thứ tự ấy ẩn trong một định lý về các cây hữu hạn, những thứ mà bạn có thể vẽ trên giấy.

@sec:pdic-opening đi vài bước vượt qua $\varepsilon_0$. @sec:pdic-veblen dựng các hàm và $\Gamma_0$, và @sec:pdic-codes biến mọi số thứ tự dưới $\Gamma_0$ thành các mã hữu hạn. @sec:pdic-girard-hirst hỏi một bước đi lên có giá bao nhiêu. @sec:pdic-ramified xếp các tập hợp vào các tầng, @sec:pdic-elimination khử các phép cắt khỏi các phép suy dẫn về chúng, và @sec:pdic-gamma chỉ ra rằng con đường này ở lại dưới $\Gamma_0$. @sec:pdic-kruskal chứng minh định lý Kruskal và tìm thấy $\Gamma_0$ trong đó. @sec:pdic-computing có các chương trình.

## Mục tiêu

Sau chương này bạn có thể:

- tính toán với các hàm $\varphi_{\alpha}$ và so sánh hai giá trị của chúng;
- viết một số thứ tự dưới $\Gamma_0$ ở dạng chuẩn của nó, và dưới dạng một mã hữu hạn;
- giải thích vì sao bước đi từ một thứ tự $X$ đến thứ tự $\omega^X$ tốn một bước nhảy;
- tìm hạng của một công thức có các tập hợp xếp theo tầng, và chiều cao của một phép suy dẫn sau khi các phép cắt của nó đã được khử;
- nói giới hạn $\Gamma_0$ có ý nghĩa gì đối với toán học có tính vị từ, điều gì về nó đã được chứng minh, và điều gì còn tranh cãi;
- chứng minh rằng trong vô hạn cây hữu hạn có một cây nhúng được vào một cây đứng sau nó.

## Kiến thức cần có

Từ F3 bạn cần các hàm chuẩn tắc và các điểm bất động của chúng (@thm:tfr-fixed-point), và số học của các số thứ tự cùng với dạng chuẩn Cantor (@thm:oar-cantor-normal-form). Từ cuốn sách này bạn cần các mã của Chương 3, các phép suy dẫn vô hạn và phép khử cắt (@sec:gent-omega-rule, @sec:gent-elimination), và đối với @sec:pdic-girard-hirst, các lý thuyết $\mathsf{RCA}_0$ và $\mathsf{ACA}_0$ của Chương 10. Bạn có thể đọc @sec:pdic-kruskal ngay sau @sec:pdic-codes.
