---
title: "Phương trình tích phân kỳ dị trên đường cong"
source: content/N24-integral-equations/07-singular-equations/index.md
source_hash: "2b306ec5"
translator: agent
reviewed_by: ""
---

Một tấm phẳng mỏng nằm trong một dòng khí và tạo với dòng khí một góc nhỏ $\alpha$. Lực nâng lớn đến mức nào? Câu trả lời phụ thuộc vào một hàm ẩn $\gamma$ trên khoảng $[-1, 1]$, và hàm này là nghiệm của một phương trình tích phân:
$$ \frac{1}{2\pi} \operatorname{PV} \int_{-1}^1 \frac{\gamma(t)}{x - t} \, dt = \alpha U \qquad (-1 < x < 1) . $$
Tích phân ở đây là một giá trị chính. Vế phải là một hằng số, thế mà phương trình có nhiều hơn một nghiệm.

::: figure fig:siec-two-solutions {fig=n24-siec-two-solutions width=0.72}
Hai nghiệm của phương trình của tấm phẳng, chia cho $\alpha U$: hàm $2\sqrt{\frac{1 - x}{1 + x}}$ tiến tới 0 tại mép sau $x = 1$, còn hàm $-\frac{2x}{\sqrt{1 - x^2}}$ không bị chặn ở cả hai mép.
:::

Các phương trình của các Chương 1, 2 và 5 có toán tử compact, và định lý luân phiên Fredholm nói rằng sự tồn tại và tính duy nhất đi đôi với nhau. Ở đây cả hai đều có thể sai, và mỗi tính chất sai theo một cách riêng. Toán tử có nhân $\frac{1}{t - x}$ không compact. David Hilbert và Henri Poincaré mở đầu việc nghiên cứu các phương trình loại này, và năm 1920, Fritz Noether chỉ ra rằng số nghiệm và số điều kiện có thể khác nhau [@noether1920f].

Nửa đầu của chương xét các đường cong kín. Ở đó, $S^2 = I$ cho ngay nghiệm của phương trình $a\varphi + bS\varphi = f$ với hệ số hằng. Nếu $a$ và $b$ là các hàm, thì cũng công thức ấy cho nghiệm sai khác một toán tử compact, và như vậy là đủ để trả lời khi nào có nghiệm. Nửa sau xét khoảng, nơi các đầu mút làm thay đổi câu trả lời. Các đa thức Chebyshev đưa ba phương trình về dạng đường chéo: phương trình của cánh, một phương trình có lôgarit và phương trình của một vết nứt.

## Mục tiêu

Sau chương này bạn có thể:

- giải $a\varphi + bS\varphi = f$ với các hằng số $a$ và $b$ trên một đường cong kín;
- tìm một toán tử chính quy hóa của một phương trình tích phân kỳ dị, và giải thích vì sao phương trình chỉ có hữu hạn nghiệm độc lập;
- dùng phương trình chuyển vị để xét xem có nghiệm hay không;
- nói được các nghiệm trơn đến mức nào;
- giải phương trình cánh máy bay, và chọn nghiệm theo dáng điệu của nó tại các đầu mút;
- tính lực nâng của một cánh mỏng;
- giải phương trình Symm trên một khoảng và trên một đường cong kín, và nói được với những kích thước nào thì phương trình này không còn có đúng một nghiệm với mỗi vế phải;
- tính toán với các tích phân phần hữu hạn, và tìm độ mở của một vết nứt;
- giải các phương trình này trên một khoảng bằng một chương trình ngắn.

## Kiến thức cần có

Chương này dựa trên Chương 6. Bạn cần toán tử $S$ (@def:plem-singular-operator, @prop:plem-principal-value), các nhân kỳ dị yếu trên một đường cong (@prop:plem-weak-kernel) và định lý Privalov (@thm:plem-privalov). Bạn cũng cần $S^2 = I$ (@thm:plem-boundary-values), phép ghép cặp (@prop:plem-pairing), nhân Hilbert (@prop:plem-hilbert-kernel), toán tử $S$ trên $L^2$ (@thm:plem-l2) và dáng điệu tại các đầu mút của một cung (@prop:plem-ends). Từ Chương 2 bạn cần các nhân kỳ dị yếu (@def:fdet-weak, @thm:fdet-weak-compact, @lem:fdet-regularity). Mục 7.6 còn dùng toán tử lôgarit và dung lượng của Chương 5 (@thm:layr-single-jump, @thm:layr-equilibrium).

Từ N7 bạn cần các toán tử compact (@prop:fred-ideal, @thm:fred-riesz), các toán tử Fredholm và chỉ số của chúng (@def:fred-operator, @def:fred-index, @thm:fred-index-stable), và các phép chiếu trong một không gian Hilbert (@prop:hilb-perp-perp). Từ N8 bạn cần chuỗi Fourier trong $L^2$ (@thm:ltwo-riesz-fischer) và định lý Fejér (@thm:fejr-fejer). Từ N3 bạn cần các đa thức Chebyshev (@def:sw-chebyshev-polynomial). Từ N6 bạn cần định lý hội tụ bị trội (@thm:mct-dominated) và định lý Fubini (@thm:fub-fubini).

Các hàm nhận giá trị phức.
