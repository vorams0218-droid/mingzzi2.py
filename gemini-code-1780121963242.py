import streamlit as st

# 페이지 설정
st.set_page_config(page_title="국어 서·논술형 AI 자동 채점 시스템", layout="wide")

st.title("📝 중학교 국어 서·논술형 AI 자동 채점 시스템")
st.markdown("---")

# 세션 상태 초기화 (채점 결과 저장용)
if "results" not in st.session_state:
    st.session_state.results = {}

# 사이드바 - 문항 선택 및 공통 지침 안내
selected_q = st.sidebar.radio(
    "채점할 문항을 선택하세요",
    ["[문항 1] 운율 (오은, '나는 오늘')", 
     "[문항 2] 상징 (이장근, '나는 지금 꽃이다')", 
     "[문항 3] 종합 비평 (정호승, '고래를 위하여')"]
)

st.sidebar.markdown("---")
st.sidebar.markdown("""
### 🚨 AI 자동 채점 핵심 원칙
1. **용어 미사용 인정**: 전문 용어 없어도 맥락상 의미가 통하면 인정
2. **선택지 특성 반영**: 자아 연결 시 선택한 속성이 명확히 드러나야 함
3. **오개념 철저 방지**: 현대시 음수율 억지 대입, 비유/운율 개념 혼동 시 감점/오답
4. **결론 방향 확인**: 조건이 요구한 최종 결론 서술 여부 검증
""")

# -------------------------------------------------------------------------
# [문항 1] 채점 화면 및 로직
# -------------------------------------------------------------------------
if selected_q == "[문항 1] 운율 (오은, '나는 오늘')":
    st.header("부제: 운율 층위 (성취수준 E 변별)")
    
    col1, col2 = st.columns([1, 1])
    with col1:
        st.subheader("📌 문항 및 작성 조건")
        st.info("**【문항】** 오은의 시 '나는 오늘'에서 말의 가락(운율)을 느끼게 하는 구절이나 표현 방식 2가지를 찾아 쓰고, 그것이 왜 운율을 형성하는지 서술하시오.")
        st.warning("""
        **[작성 조건]**
        - 시에서 반복되는 구체적인 시어나 문장 구조를 포함하여 쓸 것.
        - '반복'과 '운율'의 관계가 드러나도록 서술할 것 (결론 방향 필수).
        """)
        
    with col2:
        st.subheader("💡 채점 기준 및 로직 세부 가이드")
        st.markdown("""
        * **필수 요소**: [구절/형식] 최소 2개 명시 ('나는 오늘' 문장 반복 / '-다, -고, -며' 어미 반복) + [원리] '반복'을 통한 운율 형성 서술
        * **허용 범위**: '통사 구조의 반복'이라는 전문 용어가 없어도 "~다, ~고 같은 말끝이 반복된다"처럼 실제 현상을 정확히 짚었다면 인정.
        * **오개념 필터**: 현대시에서 고전 시가의 음수율(글자 수 반복)을 억지로 찾아내어 서술하면 오답 처리.
        """)

    student_answer_1 = st.text_area("학생 답안 입력:", height=150, placeholder="학생이 작성한 답안을 여기에 입력하거나 붙여넣으세요.")
    
    if st.button("문항 1 채점하기"):
        if not student_answer_1.strip():
            st.error("답안을 입력해주세요.")
        else:
            st.subheader("🔍 채점 AI 분석 보고서 (시뮬레이션)")
            
            # 룰 기반 및 프롬프트 검증 시뮬레이션
            has_phrase_repeat = any(x in student_answer_1 for x in ["나는 오늘", "문장", "구절"])
            has_ending_repeat = any(x in student_answer_1 for x in ["-다", "-고", "-며", "어미", "말끝", "글자"])
            has_causality = any(x in student_answer_1 for x in ["반복", "되풀이"]) and any(x in student_answer_1 for x in ["운율", "가락", "리듬"])
            misconception = any(x in student_answer_1 for x in ["음수율", "조조", "음보율"]) or ("비유" in student_answer_1 and "가락" in student_answer_1)
            
            if misconception:
                st.error("❌ **성취수준 E (조건 미충족 / 오개념 감점)**")
                st.markdown("- **사유**: 현대시에서 음수율을 적용하거나 비유적 효과를 가락 형성 원리로 오인하는 오개념이 발견되었습니다.")
            elif has_phrase_repeat and has_ending_repeat and has_causality:
                st.success("✅ **성취수준 A (조건 모두 충족)**")
                st.markdown("- **분석 결과**: '나는 오늘' 문장 구조 반복과 어미 반복을 모두 정확하게 짚어냈습니다. 전문 용어를 쓰지 않았더라도 실제 말끝 반복 현상을 올바르게 서술하였고, 반복을 통해 가락(운율)이 형성된다는 결론 방향을 명확하게 도출했습니다.")
            elif (has_phrase_repeat or has_ending_repeat) and has_causality:
                st.warning("⚠️ **성취수준 C (조건 부분 충족)**")
                st.markdown("- **분석 결과**: 반복과 운율의 관계(결론)는 서술하였으나, 가락을 느끼게 하는 구절이나 표현 방식 중 일부 요소가 누락되었거나 구체성이 떨어집니다.")
            else:
                st.error("❌ **성취수준 E (조건 미충족)**")
                st.markdown("- **사유**: 형식적 근거 없이 단순히 '리듬감이 있어서 음악 같다'는 식의 단순 감상만 나열했거나 결론 방향이 모호합니다.")

# -------------------------------------------------------------------------
# [문항 2] 채점 화면 및 로직
# -------------------------------------------------------------------------
elif selected_q == "[문항 2] 상징 (이장근, '나는 지금 꽃이다')":
    st.header("부제: 상징 층위 (성취수준 C 변별)")
    
    col1, col2 = st.columns([1, 1])
    with col1:
        st.subheader("📌 문항 및 작성 조건")
        st.info("**【문항】** 이장근의 시 '나는 지금 꽃이다'에서 '꽃'이 상징하는 바가 무엇인지 시의 내용을 바탕으로 서술하고, 현재 중학생인 '나'는 어떤 종류의 꽃인지 자신의 현재 상황이나 다짐과 연결하여 논술하시오.")
        st.warning("""
        **[작성 조건]**
        - 시에 나타난 '꽃'의 상징적 의미(가능성, 성장 등)를 반드시 포함할 것.
        - 자신의 현재 상태나 정서가 선택한 꽃의 속성과 어떻게 닮았는지 타당한 근거를 들어 서술할 것 (선택지별 특성 반영 필수).
        """)
        
    with col2:
        st.subheader("💡 채점 기준 및 로직 세부 가이드")
        st.markdown("""
        * **필수 요소**: 꽃의 상징('성장', '가능성', '가치' 등) + 자아 연결(꽃의 속성 $\\leftrightarrow$ 현재 상태/다짐 매칭)
        * **모범 답안 선택지 가이드 (다양성 보장)**: 
            1. *늦게 피는 꽃*: 느리지만 포기하지 않고 노력하여 결실을 맺겠다는 다짐과 매칭되어야 함.
            2. *개나리(먼저 피는 꽃)*: 새로운 환경에 빠르게 적응하여 밝은 에너지를 주겠다는 특성과 매칭되어야 함.
            3. *기타(가시가 있는 꽃, 뿌리가 단단한 꽃 등)*: 각 꽃의 내면적 속성과 인과관계가 타당해야 함.
        * **오개념/감점 필터**: "장미를 제일 좋아해서 장미다" 같은 단순 선호 나열이나 일차원적 사전 의미("꽃은 식물이다")에 머문 경우 감점.
        """)

    student_answer_2 = st.text_area("학생 답안 입력:", height=150, placeholder="학생이 작성한 답안을 여기에 입력하거나 붙여넣으세요.")
    
    if st.button("문항 2 채점하기"):
        if not student_answer_2.strip():
            st.error("답안을 입력해주세요.")
        else:
            st.subheader("🔍 채점 AI 분석 보고서 (시뮬레이션)")
            
            # 핵심 키워드 체크
            has_symbol = any(x in student_answer_2 for x in ["가능성", "성장", "가치", "꿈", "잠재력", "아름다운", "존재"])
            
            # 선택지별 속성 매칭 정밀 확인
            has_matching_logic = False
            selected_flower = "미확인"
            
            if "늦게 피는" in student_answer_2 or "느린" in student_answer_2:
                selected_flower = "늦게 피는 꽃"
                if any(x in student_answer_2 for x in ["포기하지 않고", "열심히", "노력", "나중에", "결국"]):
                    has_matching_logic = True
            elif "개나리" in student_answer_2 or "먼저" in student_answer_2:
                selected_flower = "개나리 / 먼저 피는 꽃"
                if any(x in student_answer_2 for x in ["빠르게", "적응", "밝은", "에너지", "먼저"]):
                    has_matching_logic = True
            elif any(x in student_answer_2 for x in ["장미", "가시", "단단한"]):
                selected_flower = "기타 구체적 꽃"
                if any(x in student_answer_2 for x in ["왜냐하면", "때문", "상황", "다짐", "닮았"]):
                    has_matching_logic = True

            # 단순 선호 확인
            simple_like = "좋아해서" in student_answer_2 and not ("왜냐하면" in student_answer_2 or "때문" in student_answer_2)

            if simple_like or ("예뻐서" in student_answer_2 and len(student_answer_2) < 60):
                st.error("❌ **성취수준 E (조건 미충족)**")
                st.markdown(f"- **사유**: 단별적 해석에 그쳤습니다. '{selected_flower}'에 대한 단순 선호도 나열일 뿐, 내면적 깊이나 인과관계(꽃의 속성 $\\leftrightarrow$ 자신의 상황)가 드러나지 않습니다.")
            elif has_symbol and has_matching_logic:
                st.success("✅ **성취수준 A (조건 모두 충족)**")
                st.markdown(f"- **선택 유형**: `{selected_flower}` 매칭형 모범 답안 진입\n- **분석 결과**: 시적 맥락에서의 꽃의 상징성('성장/가능성')을 정확하게 인지하고 있으며, 자신이 선택한 꽃의 속성과 본인의 다짐/상황을 인과적으로 훌륭하게 연결하여 서술했습니다.")
            elif has_symbol or has_matching_logic:
                st.warning("⚠️ **성취수준 C (조건 부분 충족)**")
                st.markdown("- **분석 결과**: 상징적 의미는 적었으나 자기 이야기와의 구체적 연결이 다소 부족하거나, 반대로 본인의 다짐은 명확하나 시어 본연의 상징적 의미(성장, 가능성 등) 서술이 결여되어 조건이 부분 누락되었습니다.")
            else:
                st.error("❌ **성취수준 E (조건 미충족)**")
                st.markdown("- **사유**: 시어 분석과 자기 성찰 중 하나의 축이 완전히 누락되었거나 표면적인 사전적 의미 분석에 머물렀습니다.")

# -------------------------------------------------------------------------
# [문항 3] 채점 화면 및 로직
# -------------------------------------------------------------------------
elif selected_q == "[문항 3] 종합 비평 (정호승, '고래를 위하여')":
    st.header("부제: 비유·상징 종합 비평 (성취수준 A 변별)")
    
    col1, col2 = st.columns([1, 1])
    with col1:
        st.subheader("📌 문항 및 작성 조건")
        st.info("**【문항】** 배우지 않은 새로운 시(정호승, 「고래를 위하여」)에서 주요 비유 표현(혹은 상징적 시어)을 하나 고르고, 그것이 작품 전체의 주제를 효과적으로 전달하는 데 어떤 역할을 하는지 주체적으로 분석하여 한 단락의 비평문으로 쓰시오.")
        st.warning("""
        **[작성 조건]**
        - 작품에서 찾아낸 비유·상징 표현과 그것이 의미하는 바(원관념이나 속성)를 명시할 것.
        - 해당 표현이 주제를 부각하는 효과를 논리적 근거와 함께 한 단락(4문장 이상)으로 서술할 것 (형식 및 결론 방향 필수).
        """)
        
    with col2:
        st.subheader("💡 채점 기준 및 로직 세부 가이드")
        st.markdown("""
        * **필수 요소**: [표현] '고래' 또는 '푸른 바다' + [원관념] '꿈/희망' 또는 '넓은 세계' + [수사효과] 구체화, 시각화, 주제 부각 + [형식] 4문장 이상
        * **용어 미사용 허용**: '추상적 개념의 구체화' 같은 평론 전문 용어가 없더라도, **"보이지 않는 꿈을 눈에 보이는 커다란 동물인 고래로 나타내어 생생하다"**처럼 풀어 썼다면 만점 인정.
        * **창의적 해석 예외**: 데이터셋에 없는 참신하고 새로운 논리적 해석이라도 타당성이 있다면 정답 범주에 포함 (★교사 검수 안내 필수).
        * **오개념/형식 감점**: 기존 학습지의 시어 키워드('나비', '꽃')를 무작정 적거나, 단순 독후감 형태의 주관적 호오 표현만 나열한 경우, 3문장 이하인 경우 하위 수준 처리.
        """)

    student_answer_3 = st.text_area("학생 답안 입력:", height=180, placeholder="학생이 작성한 답안을 여기에 입력하거나 붙여넣으세요.")
    
    if st.button("문항 3 채점하기"):
        if not student_answer_3.strip():
            st.error("답안을 입력해주세요.")
        else:
            st.subheader("🔍 채점 AI 분석 보고서 (시뮬레이션)")
            
            # 문장 수 계산 (단순 마침표 기준 표기)
            sentence_count = len([s for s in student_answer_3.split('.') if s.strip()])
            
            # 키워드 체크
            has_whale = "고래" in student_answer_3
            has_sea = "바다" in student_answer_3
            has_core_meaning = any(x in student_answer_3 for x in ["꿈", "희망", "이상", "세계", "마음", "세상"])
            
            # 풀어서 쓴 표현식이나 수사적 효과 인정 여부 확인
            has_effect = any(x in student_answer_3 for x in ["시각", "구체", "생동감", "주제", "부각", "전달", "보이는", "느낌", "웅장"])
            
            # 기존 학습지 오개념 대입 필터
            wrong_learning_transfer = "나비" in student_answer_3 or ("오은" in student_answer_3 and "고래" not in student_answer_3)

            # 1차 평가 대시보드 출력
            st.text(f"📊 검측 지표 -> 문장 수: {sentence_count}개 | 대상 시어 식별 여부: {has_whale or has_sea}")

            if wrong_learning_transfer:
                st.error("❌ **성취수준 E (오개념 감점)**")
                st.markdown("- **사유**: 새로운 텍스트임에도 기존 수업 시간에 배운 작품의 핵심 키워드('나비', '꽃' 등)를 맹목적으로 대입하여 오답 처리되었습니다.")
            
            elif sentence_count < 4:
                st.warning("⚠️ **성취수준 C 또는 E (형식 미달)**")
                st.markdown(f"- **사유**: 작성 조건에 명시된 '4문장 이상의 단락' 구성을 충족하지 못했습니다. (현재 {sentence_count}문장)\n- 내용적 측면이 우수하더라도 형식 조건 미달로 인해 성취수준 A 승격이 불가능합니다.")
                
            elif (has_whale or has_sea) and has_core_meaning and has_effect:
                st.success("✅ **성취수준 A 후보 (조건 충족)**")
                st.markdown("- **분석 결과**: 비유·상징 표현의 원관념과 효과가 유기적으로 잘 묘사되었습니다. 비평 용어를 화려하게 쓰지 않고 의미를 풀어서 설명한 맥락도 정상 통과되었습니다.")
                
                # 교사 최종 검수 알림 (지침 적용)
                st.info("💡 **[교사 확인 필수 영역]** 본 문항은 주체적 비평 능력을 요구하는 A수준 변별 문항입니다. 학생의 분석이 독창적이거나 참신한 논리를 담고 있는 경우, AI가 놓친 문학적 다양성을 보장하기 위해 최종 정성 평가는 교사가 직접 확인 후 승인해 주세요.")
            
            elif (has_whale or has_sea) and not has_effect:
                st.warning("⚠️ **성취수준 C (조건 부분 충족)**")
                st.markdown("- **분석 결과**: 시어의 선정과 표면적 의미는 도출했으나, 이것이 독자에게 주는 효과나 주제 전달 측면의 비평적 논리 근거(결론 방향)가 부족하여 주관적 감상 나열에 그쳤습니다.")
            else:
                st.error("❌ **성취수준 E (조건 미충족)**")
                st.markdown("- **사유**: 시의 수사적 장치에 대한 구조적 분석이 전혀 없으며, 단순히 '멋있다', '좋은 시다' 식의 독후감상 형태에 머물렀습니다.")