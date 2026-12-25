---
title: "Nghiệm yếu và định lý Lax-Milgram"
source: content/N11-elliptic-equations/03-weak-solutions/index.md
source_hash: "9582dd07"
translator: agent
reviewed_by: ""
---

Bức tường của một ngôi nhà được làm bằng gạch và xốp. Bên trong ấm, bên ngoài lạnh. Phương trình truyền nhiệt chứa độ dẫn nhiệt $A(x)$, và $A$ có bước nhảy ở chỗ lớp gạch kết thúc. Tại đó nhiệt độ có một điểm gãy, nên phương trình không thể đúng theo nghĩa cổ điển. Nhưng bức tường có một nhiệt độ, và ta muốn tính nó.

Lối ra là đòi hỏi ít hơn ở một nghiệm: nghiệm có một đạo hàm yếu, và phương trình đúng sau khi lấy tích phân với mọi hàm thử. Chương này cho thấy với những nghiệm như vậy thì sự tồn tại rất dễ chứng minh. Một định lý của N7 về các không gian Hilbert, định lý Lax-Milgram, cho ngay sự tồn tại đối với mọi hệ số đo được và bị chặn.

::: figure fig:ewk-opening {fig=n11-ewk-opening width=0.95}
Một bức tường gồm hai lớp có độ dẫn nhiệt $1$ và $4$. (a) Nhiệt độ. Nó liên tục, và độ dốc của nó có bước nhảy tại chỗ nối. (b) Độ dẫn nhiệt $A$, độ lớn $|u'|$ của độ dốc, và tích $q$ của chúng. Tích này như nhau trong cả hai lớp.
:::

Cái ta mất là tính trơn: ta chỉ biết một nghiệm yếu là một phần tử của $H^1$. Các Chương 4, 6, 7 và 9 lấy lại tính trơn, từng bước một, dưới các điều kiện ngày càng yếu đối với các hệ số.

## Mục tiêu

Sau chương này bạn có thể:

- viết một phương trình eliptic ở dạng yếu, và đọc ra điều kiện trên một mặt mà tại đó các hệ số có bước nhảy;
- nói những dữ liệu nào được phép ở vế phải, và viết chúng dưới dạng $f_0 - \operatorname{div} F$;
- chứng minh sự tồn tại và tính duy nhất, cùng một ước lượng, bằng định lý Lax-Milgram;
- dùng định lý luân phiên Fredholm khi dạng song tuyến tính không cưỡng bức;
- đưa các điều kiện Dirichlet, Neumann và Robin vào không gian hoặc vào dạng song tuyến tính;
- nói điều gì xảy ra với các nghiệm khi các hệ số hội tụ hoặc dao động;
- tính một nghiệm yếu bằng phần tử hữu hạn, và dự đoán sai số.

## Kiến thức cần có

Từ Chương 1: các không gian $H^1(U)$ và $H_0^1(U)$ (@def:esb-sobolev-space), vết (@thm:esb-trace) và phép tích phân từng phần (@cor:esb-green). Từ Chương 2: tính compact (@thm:esm-rellich-kondrachov) và bất đẳng thức Poincaré-Wirtinger (@thm:esm-poincare-wirtinger). Từ N7: định lý Lax-Milgram (@thm:hilb-lax-milgram), phương pháp Galerkin (@prop:hilb-galerkin) và định lý luân phiên Fredholm (@thm:fred-alternative). Từ N9: bất đẳng thức Poincaré khi giá trị biên bằng không (@prop:psv-poincare).

$U$ là một tập con mở khác rỗng của $\mathbb{R}^n$, $n \ge 1$. Ta viết $D(u, v) = \int_U \nabla u \cdot \nabla v \, dx$ như trong N9, và $\lVert \cdot \rVert$ không có chỉ số là chuẩn của $L^2(U)$. Với $U$ bị chặn, gọi $d$ là khoảng cách giữa hai mặt phẳng song song kẹp $U$ ở giữa. Khi đó $\lVert u \rVert \le \frac d\pi \lVert \nabla u \rVert$ với mọi $u \in H_0^1(U)$ theo @prop:psv-poincare, và do đó
$$ \lVert u \rVert_{H^1(U)}^2 \le \Big( 1 + \frac{d^2}{\pi^2} \Big) \lVert \nabla u \rVert^2 \qquad \text{với } u \in H_0^1(U) . $$ {#eq:ewk-poincare}
