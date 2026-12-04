from fpdf import FPDF

# 1. Setup the PDF class
class BriefingPDF(FPDF):
    def header(self):
        pass
    def footer(self):
        pass

# 2. Create the PDF instance
pdf = BriefingPDF(orientation='P', unit='mm', format='Letter')
pdf.add_page()
pdf.set_auto_page_break(auto=True, margin=15)

# 3. Set font to Courier (Monospaced) for the typewriter look
# Note: Courier is standard, so it doesn't need external font files.
pdf.set_font("Courier", size=10)

# 4. The Content (MIT V3 Updated)
# We use standard ASCII characters for the border to ensure it prints on all systems.
content = """+-----------------------------------------------------------------------------+
|  FORM TAD-99                                            COPY 01 OF 01       |
|  UNITED STATES DEPARTMENT OF HIGH ENERGY PHYSICS                            |
|  TEMPORAL ANOMALIES DIVISION (TAD)                                          |
|                                                                             |
|  / / / / / / /  T O P   S E C R E T  / / / / / / /                          |
+-----------------------------------------------------------------------------+
|                                                                             |
|  WARNING: THIS DOCUMENT CONTAINS SENSITIVE COMPARTMENTED INFORMATION.       |
|  UNAUTHORIZED DISCLOSURE IS PUNISHABLE UNDER THE ESPIONAGE ACT.             |
|                                                                             |
+-----------------------------------------------------------------------------+

DATE:  25 DECEMBER 2025
TO:    OPERATIONAL TEAM ALPHA
FROM:  DR. V. HESS, DIRECTOR
SUBJ:  OPERATION EVENT HORIZON
REF:   TAD-2025-1225-MUON

CLASSIFICATION: TOP SECRET // EYES ONLY // LEVEL 5
-------------------------------------------------------------------------------

1.0 SITUATION ASSESSMENT

    Cosmic ray muons are born when cosmic radiation strikes the upper
    atmosphere. 
    
    DATA: Half-life: 2.2us. 
    
    ANALYSIS: They should decay long before reaching the ground. And yet,
    10,000 per m^2 reach sea level every minute -- passing through this room,
    this paper, you, right now.
    
    THEORY: The only explanation is RELATIVISTIC TIME DILATION. Moving at
    99.97% the speed of light, time slows for them. They cheat death through
    the geometry of spacetime.

    MISSION OBJECTIVE:
    Your camera sensor was a thimble catching rain. This package contains a
    bucket. You are to construct THE EVENT HORIZON -- a combined analog/digital
    detection system -- to provide visual and digital confirmation of Einstein's
    Special Relativity.

2.0 PERSONNEL DOSSIERS

    [ LEAD SCIENTIST ] ....................................... CODENAME: DAD
    CLEARANCE: Alpha-1
    ROLE: Mission Originator, Principal Investigator.
    PROFILE: Agency surveillance identified improvised detection attempts
             demonstrating sound theoretical understanding and operational
             tenacity. Command was impressed.
    ASSIGNMENT: Optical shielding protocol, system integration, data 
                interpretation.

    [ FIELD ENGINEER ] ................................. AGENT JOHN "JUNIOR"
    CLEARANCE: Beta-Technical
    ROLE: Primary Fabricator.
    SPECIALIZATION: Arduino, 3D Printing, Soldering Under Pressure.
    NOTE: If the soldering fails, the mission fails.

    [ VISUAL ANALYTICS ] ....................................... AGENT JAMIE
    CLEARANCE: Beta-Visual
    ROLE: Cloud Chamber Observation Lead, Mission Graphics.
    PROFILE: Has flagged target designation "Muon" as humorous.
    RESPONSE: Classified as MORALE ENHANCEMENT. Authorized.

3.0 ASSET MANIFEST

    UNIT 1: THE ANALOG VISUALIZER
    Model: Cloud Chamber (Arbor Scientific P2-7030).
    Specs: Supersaturated vapor environment. Muons leave visible ionization
    trails.
    Designation: "THE GHOST TRAP"

    UNIT 2: THE DIGITAL INTERCEPTOR
    Model: CosmicWatch Scintillation Counter (MIT V3).
    Specs: 5cm x 5cm detection medium. Thousands of times more capture area.
    Status: DISASSEMBLED. ASSEMBLY REQUIRED.

    OPERATIONAL CONFIGURATION "THE STACK":
    Position Unit 2 atop Unit 1. When the detector fires, observe the chamber
    for a simultaneous vapor trail. Ghost meets data. Einstein confirmed.

4.0 BLACK OPS ADDENDUM -- PROJECT SHUTTER SYNC

    [ OPTIONAL PROTOCOL ]
    FEASIBILITY: Probable.
    INSTRUCTIONS: Modify Arduino firmware to output trigger signal upon muon
    detection. Connect to Lead Scientist's DSLR.
    RESULT: Automated particle photography -- the camera captures only when a
    muon is present.
    
    Proceed after primary objectives achieved.

-------------------------------------------------------------------------------
The universe is not what it seems. Good luck, Agents.

APPROVED FOR RELEASE:

      V. Hess
__________________________
DR. V. HESS
DIRECTOR, TEMPORAL ANOMALIES DIVISION

+-----------------------------------------------------------------------------+
|  TOP SECRET // TAD-2025-1225-MUON // PAGE 1 OF 1                            |
+-----------------------------------------------------------------------------+"""

# 5. Write content to PDF
# We encode to latin-1 to handle any potential encoding mismatches gracefully
pdf.multi_cell(0, 5, content)

# 6. Output the file
filename = "Mission_Brief_Final.pdf"
pdf.output(filename)
print(f"Success! Document generated: {filename}")