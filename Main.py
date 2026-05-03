"""
JARVIS - Main Application Entry Point
Orchestrates all backend modules and provides the main interaction loop
"""

import os
import sys
import threading
from time import sleep
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Import backend modules
from Backend.Model import FirstLayerDMM
from Backend.Chatbot import chat, get_greeting, clear_history
from Backend.TextToSpeech import speak, speak_async, stop, is_speaking
from Backend.Automation import (
    execute_task, open_chrome_with_profile, open_vscode,
    # Verified operations
    empty_recycle_bin_verified, delete_item_verified, create_folder_verified,
    close_folder, close_all_folders, switch_to_app, open_app_verified
)
from Backend.ImageGeneration import generate_image, open_generated_image
from Backend.RealtimeSearchEngine import answer_realtime_question

# ═══════════════════════════════════════════════════════════════
# NEW: ROBUST IMAGE GENERATION & VERIFICATION
# ═══════════════════════════════════════════════════════════════

try:
    from Backend.robust_image_generation import get_image_generator, generate_image_robust
    HAS_ROBUST_IMAGE = True
except ImportError:
    HAS_ROBUST_IMAGE = False

# ═══════════════════════════════════════════════════════════════
# PHASE 5: COMPOUND PROMPT & MULTI-LANGUAGE SUPPORT
# ═══════════════════════════════════════════════════════════════

try:
    from Backend.Core.task_planner import plan_task_chain, is_compound_prompt, execute_chain
    from Backend.Core.language_processor import (
        normalize_to_english, detect_language, 
        record_input_language, is_confirmation
    )
    HAS_TASK_PLANNER = True
except ImportError as e:
    print(f"Task planner not available: {e}")
    HAS_TASK_PLANNER = False

# ═══════════════════════════════════════════════════════════════
# PHASE 6: CONVERSATIONAL INTELLIGENCE
# ═══════════════════════════════════════════════════════════════

try:
    from Backend.Core.intent_classifier import (
        classify_intent, IntentType, IntentResult,
        should_execute_action
    )
    HAS_INTENT_CLASSIFIER = True
except ImportError as e:
    print(f"Intent classifier not available: {e}")
    HAS_INTENT_CLASSIFIER = False

# ═══════════════════════════════════════════════════════════════
# PHASE 7: MEMORY & LANGUAGE INTELLIGENCE
# ═══════════════════════════════════════════════════════════════

try:
    from Backend.Core.memory import get_memory_manager
    from Backend.Core.language_processor import (
        get_response_in_user_language, get_response_language,
        detect_language as detect_lang
    )
    from Backend.Core.system_awareness import (
        take_screenshot, explore_folder, open_folder_in_explorer,
        create_folder_at_path, describe_folder_verbally
    )
    HAS_PHASE7 = True
    memory_manager = get_memory_manager()  # FIXED: guard memory init
except Exception as e:
    print(f"Warning: Memory manager unavailable: {e}")  # FIXED: safe memory init warning
    HAS_PHASE7 = False
    memory_manager = None

def safe_memory_call(fn, *args, default=None):
    try:
        if memory_manager:
            return fn(*args)
    except Exception as e:
        print(f"[Memory] Warning: {e}")
    return default  # FIXED: safe memory wrapper

# Try to import scheduler
try:
    from Backend.Core.scheduler import TaskScheduler
    from config import SCHEDULED_TASKS_PATH
    scheduler = TaskScheduler(SCHEDULED_TASKS_PATH)
    HAS_SCHEDULER = True
except Exception:
    scheduler = None
    HAS_SCHEDULER = False

# ═══════════════════════════════════════════════════════════════
# PHASE 4: AUTONOMOUS BEHAVIOR MODULES
# ═══════════════════════════════════════════════════════════════

try:
    from Backend.Core.silent_observer import get_observer, observe_event
    from Backend.Core.proactive_engine import get_proactive_engine
    from Backend.Core.pattern_analyzer import get_pattern_analyzer, record_action
    from Backend.Core.window_tracker import get_window_tracker
    from Backend.Core.health_trends import get_health_trends
    from Backend.Core.dialog_manager import get_dialog_manager, process_query as process_dialog
    from Backend.Core.reasoning import get_reasoning_engine, record_action as record_reasoning
    from Backend.Core.trust_behaviors import get_trust_manager
    from Backend.Core.session_lock import get_session_lock, check_command
    from Backend.Core.audit_log import get_audit_log, log_action
    HAS_PHASE4 = True
except ImportError as e:
    print(f"Phase 4 modules not fully available: {e}")
    HAS_PHASE4 = False

# Data file paths
DATA_DIR = Path(__file__).parent / "Data"
DATA_DIR.mkdir(exist_ok=True)
STATUS_FILE = DATA_DIR / "Status.data"
RESPONSES_FILE = DATA_DIR / "Responses.data"

# Global state
is_running = True
current_response = ""

def update_status(status: str):
    """Update the main status file."""
    try:
        with open(STATUS_FILE, "w") as f:
            f.write(status)
    except Exception:
        pass

def save_response(response: str):
    """Save the current response for GUI display."""
    global current_response
    current_response = response
    try:
        with open(RESPONSES_FILE, "w", encoding="utf-8") as f:
            f.write(response)
    except Exception:
        pass

def process_task(task: str) -> str:
    """
    Process a single task from the decision model.
    
    Args:
        task: Task string from FirstLayerDMM
        
    Returns:
        Response string
    """
    task = task.strip()
    
    # Parse task type and data
    if task.startswith("general "):
        query = task[8:]  # Remove "general "
        return chat(query)
    
    elif task.startswith("realtime "):
        query = task[9:]  # Remove "realtime "
        return answer_realtime_question(query)
    
    elif task.startswith("open "):
        target = task[5:]  # Remove "open "
        return execute_task("open", target)
    
    elif task.startswith("close "):
        target = task[6:]  # Remove "close "
        return execute_task("close", target)
    
    elif task.startswith("play "):
        song = task[5:]  # Remove "play "
        return execute_task("play", song)
    
    elif task.startswith("generate image "):
        prompt = task[15:]  # Remove "generate image "
        
        # Use robust image generation if available
        if HAS_ROBUST_IMAGE:
            result = generate_image_robust(prompt)
        else:
            result = generate_image(prompt)
            
        if result["success"]:
            open_generated_image(result["filepath"])
            return result["message"]
        return result["message"]
    
    elif task.startswith("system "):
        command = task[7:]  # Remove "system "
        return execute_task("system", command)
    
    elif task.startswith("content "):
        topic = task[8:]  # Remove "content "
        return execute_task("content", topic)
    
    elif task.startswith("google search "):
        query = task[14:]  # Remove "google search "
        return execute_task("google search", query)
    
    elif task.startswith("youtube search "):
        query = task[15:]  # Remove "youtube search "
        return execute_task("youtube search", query)
    
    elif task.startswith("reminder "):
        reminder = task[9:]
        if HAS_SCHEDULER and scheduler:
            result = scheduler.schedule_reminder(reminder, reminder)
            if result:
                from datetime import datetime
                trigger_time = datetime.fromisoformat(result.trigger_time)
                formatted = trigger_time.strftime("%I:%M %p on %A, %B %d")
                return f"Reminder set for {formatted}."
            else:
                return f"I couldn't parse the time for your reminder: {reminder}"
        else:
            return f"Reminder noted: {reminder}."
            
    elif task.startswith("write "):
        data = task[6:]  # Remove "write "
        return execute_task("write", data)
    
    elif task.startswith("create folder "):
        data = task[14:] # Remove "create folder "
        return execute_task("create folder", data)
    
    elif task.startswith("delete "):
        data = task[7:] # Remove "delete "
        # Use verified delete for proper feedback
        message, success = delete_item_verified(data)
        return message
    
    # ═══════════════════════════════════════════════════════════════
    # WINDOW/FOLDER CONTROL (THREAD-SAFE)
    # Uses PyQt signals when in GUI mode for thread safety
    # ═══════════════════════════════════════════════════════════════
    
    elif task.startswith("open folder ") or task.startswith("open my "):
        # Extract folder name
        if task.startswith("open folder "):
            folder_name = task[12:].strip()
        else:
            folder_name = task[8:].strip()  # "open my X"
        
        # Use signal-based approach for GUI thread safety
        try:
            from Backend.Core.folder_signal import request_open_folder
            request_open_folder(folder_name)
            return f"Opening {folder_name} folder..."  # Actual result comes via signal
        except ImportError:
            # Fallback for text mode (no Qt signals)
            try:
                from Backend.Core.window_manager import open_folder
                message, success = open_folder(folder_name)
                return message
            except Exception as e:
                return f"Error opening folder: {e}"
    
    elif task.startswith("close folder"):
        folder_name = task[12:].strip() if len(task) > 12 else None
        
        try:
            from Backend.Core.folder_signal import request_close_folder
            request_close_folder(folder_name or "")
            return f"Closing folder..."
        except ImportError:
            message, success = close_folder(folder_name)
            return message
    
    elif "close all folders" in task or "close all explorer" in task:
        try:
            from Backend.Core.folder_signal import request_close_all_folders
            request_close_all_folders()
            return "Closing all folder windows..."
        except ImportError:
            message, success = close_all_folders()
            return message
    
    elif task.startswith("switch to "):
        app_name = task[10:].strip()
        message, success = switch_to_app(app_name)
        return message
    
    # ═══════════════════════════════════════════════════════════════
    # NEW INTELLIGENT CAPABILITIES
    # ═══════════════════════════════════════════════════════════════
    
    elif task.startswith("recycle bin "):
        action = task[12:].strip().lower()  # Remove "recycle bin "
        try:
            from Backend.Core.system_awareness import open_recycle_bin
            if "open" in action:
                return open_recycle_bin()
            elif "empty" in action or "clear" in action or "delete" in action:
                # Use verified empty recycle bin
                message, success = empty_recycle_bin_verified()
                return message
            return "Unknown recycle bin action."
        except Exception as e:
            return f"Recycle bin error: {e}"
    
    elif task.startswith("create file "):
        data = task[12:]  # Remove "create file "
        try:
            from Backend.Core.system_awareness import create_file
            # Parse: "filename in folder"
            if " in " in data:
                parts = data.split(" in ", 1)
                filename = parts[0].strip()
                folder = parts[1].strip()
                return create_file(filename, folder)
            else:
                return create_file(data.strip())
        except Exception as e:
            return f"File creation error: {e}"
    
    elif task.startswith("project "):
        data = task[8:]  # Remove "project "
        try:
            from Backend.Core.system_awareness import full_project_workflow
            from Backend.Core.memory import get_memory_manager
            
            # Parse project name and location
            location = "desktop"
            if " on " in data.lower():
                parts = data.lower().split(" on ", 1)
                folder_name = parts[0].strip()
                location = parts[1].strip()
            elif " in " in data.lower():
                parts = data.lower().split(" in ", 1)
                folder_name = parts[0].strip()
                location = parts[1].strip()
            else:
                folder_name = data.strip()
            
            result = full_project_workflow(folder_name, location=location)
            
            # Track folder for personalization
            try:
                memory = get_memory_manager()
                memory.remember("last_working_folder", folder_name, category="usage")
            except:
                pass
            
            return result
        except Exception as e:
            return f"Project creation error: {e}"
    
    elif task == "system status" or task.startswith("system status"):
        try:
            from Backend.Core.system_awareness import format_system_status
            return format_system_status()
        except Exception as e:
            return f"Status check error: {e}"
    
    elif task.startswith("find file "):
        filename = task[10:].strip()
        try:
            from Backend.Core.system_awareness import find_file
            path = find_file(filename)
            if path:
                return f"I found the file at {path}."
            return f"I couldn't find a file named {filename} in your common folders."
        except Exception as e:
            return f"Error finding file: {e}"

    elif task.startswith("remember "):
        data = task[9:]  # Remove "remember "
        try:
            from Backend.Core.memory import get_memory_manager
            memory = get_memory_manager()
            
            # Parse what to remember
            if "name " in data.lower():
                name = data.lower().split("name ", 1)[1].strip().title()
                memory.update_user_profile(name=name)
                return f"I'll remember that, {name}."
            else:
                memory.remember("user_preference", data, category="preferences")
                return "Noted."
        except Exception as e:
            return f"Memory error: {e}"
    
    elif task == "exit":
        global is_running
        is_running = False
        return "Goodbye. It was a pleasure assisting you."
    
    else:
        return chat(task)

def process_query(query: str) -> str:
    """
    Process a user query with full intelligence features.
    Includes: context tracking, emotion detection, permission levels, clarification,
    compound prompt handling, and multi-language support.
    
    Args:
        query: User's input query
        
    Returns:
        Combined response from all tasks
    """
    update_status("processing")
    
    try:
        # ═══════════════════════════════════════════════════════════════
        # PHASE 5: LANGUAGE NORMALIZATION
        # ═══════════════════════════════════════════════════════════════
        
        original_query = query
        if HAS_TASK_PLANNER:
            # Record language for response preference
            record_input_language(query)
            
            # Check if this is a confirmation to a pending action
            is_confirm, is_positive = is_confirmation(query)
            if is_confirm:
                # Handle confirmation through context system
                pass  # Let the context handler below manage it
            else:
                # Normalize non-English commands
                language = detect_language(query)
                if language in ['ur', 'mixed']:
                    query = normalize_to_english(query)
                    print(f"[Language] Normalized: {original_query} → {query}")
        
        # ═══════════════════════════════════════════════════════════════
        # PHASE 6: CONVERSATIONAL INTELLIGENCE
        # ═══════════════════════════════════════════════════════════════
        
        if HAS_INTENT_CLASSIFIER:
            # Classify intent BEFORE trying to execute
            intent_result = classify_intent(query)
            
            print(f"[Intent] {intent_result.intent_type.value} (confidence: {intent_result.confidence:.0%})")
            
            # Handle non-instruction intents conversationally
            if not intent_result.should_execute:
                if intent_result.intent_type == IntentType.INFORMATION:
                    # User is sharing info - try to extract and save identity
                    response = None
                    
                    # Phase 7: Extract identity from user's statement
                    if HAS_PHASE7 and memory_manager:
                        identity_response = safe_memory_call(
                            memory_manager.process_identity_statement,
                            original_query,
                            default=None
                        )  # FIXED: safe memory call
                        if identity_response:
                            response = identity_response
                            # Respond in user's language
                            detected = detect_lang(original_query) if HAS_TASK_PLANNER else 'en'
                            if detected in ['ur', 'mixed']:
                                response = get_response_in_user_language(response, detected)
                    
                    if not response:
                        response = intent_result.suggested_response or "I'm listening. Go ahead."
                        detected = detect_lang(original_query) if HAS_TASK_PLANNER else 'en'
                        if detected in ['ur', 'mixed'] and HAS_PHASE7:
                            response = get_response_in_user_language(response, detected)
                    
                    save_response(response)
                    return response
                
                elif intent_result.intent_type == IntentType.INCOMPLETE:
                    # Needs clarification
                    response = intent_result.clarification_needed or "Could you tell me more?"
                    # Respond in user's language
                    if HAS_PHASE7 and HAS_TASK_PLANNER:
                        detected = detect_lang(original_query)
                        if detected in ['ur', 'mixed']:
                            response = get_response_in_user_language(response, detected)
                    save_response(response)
                    return response
                
                elif intent_result.intent_type == IntentType.CONVERSATION:
                    # Casual conversation - let chatbot handle naturally
                    response = chat(query)
                    # Respond in user's language
                    if HAS_PHASE7 and HAS_TASK_PLANNER:
                        detected = detect_lang(original_query)
                        if detected in ['ur', 'mixed']:
                            response = get_response_in_user_language(response, detected)
                    save_response(response)
                    return response
                
                elif intent_result.intent_type == IntentType.QUESTION:
                    # Question - let chatbot answer (may need realtime for some)
                    # Check if it's a realtime question
                    if any(word in query.lower() for word in ['weather', 'news', 'price', 'stock', 'today', 'current']):
                        response = answer_realtime_question(query)
                    else:
                        response = chat(query)
                    # Respond in user's language
                    if HAS_PHASE7 and HAS_TASK_PLANNER:
                        detected = detect_lang(original_query)
                        if detected in ['ur', 'mixed']:
                            response = get_response_in_user_language(response, detected)
                    save_response(response)
                    return response
        
        # ═══════════════════════════════════════════════════════════════
        # PHASE 4: SESSION LOCK & DIALOG PROCESSING
        # ═══════════════════════════════════════════════════════════════
        
        if HAS_PHASE4:
            # Check session lock first
            allowed, block_msg = check_command(query)
            if not allowed:
                return block_msg
            
            # Process through dialog manager for corrections/follow-ups
            dialog_result = process_dialog(query)
            if dialog_result["type"] in ["correction", "followup"]:
                query = dialog_result["processed"]
            
            # Observe the query
            observe_event("command", {"query": query})
            
            # Record for pattern analysis
            record_action("query", query)
        
        # ═══════════════════════════════════════════════════════════════
        # PHASE 3: CONTEXT & EMOTION INTEGRATION
        # ═══════════════════════════════════════════════════════════════
        
        # Get conversation context
        try:
            from Backend.Core.context import get_context, resolve_references
            context = get_context()
            
            # Check for pending action (confirmation/clarification)
            if context.has_pending_action():
                resolved, action_data = context.resolve_pending(query)
                if resolved:
                    if action_data.get("cancelled"):
                        return "Cancelled."
                    if action_data.get("confirmed"):
                        # Re-process the original action with confirmation
                        pending = context.pending_action
                        if pending:
                            return process_task(f"{pending.intent} {pending.data.get('target', '')}")
                    if action_data.get("clarification"):
                        # Use clarification to complete the action
                        clarified = action_data["clarification"]
                        pending = context.pending_action
                        if pending:
                            return process_task(f"{pending.intent} {clarified}")
            
            # Resolve references like "it", "that"
            query = resolve_references(query)
            
        except Exception:
            context = None
        
        # Detect emotion
        emotion = "neutral"
        try:
            from Backend.Core.emotion import detect_emotion, adjust_for_emotion
            emotion, confidence = detect_emotion(query)
        except Exception:
            pass
        
        # ═══════════════════════════════════════════════════════════════
        # PHASE 5: COMPOUND PROMPT HANDLING
        # ═══════════════════════════════════════════════════════════════
        
        if HAS_TASK_PLANNER and is_compound_prompt(query):
            print(f"[Planner] Compound prompt detected: {query}")
            
            # Plan the task chain
            chain = plan_task_chain(query)
            
            if chain.steps:
                print(chain.get_summary())
                
                # Execute the chain with our process_task function
                result = execute_chain(chain, process_task)
                
                # Log the compound action
                if context:
                    context.add_exchange(original_query, result, "compound", emotion)
                
                if HAS_PHASE4:
                    log_action("compound", query, result[:100], permission_level="safe")
                
                save_response(result)
                return result
        
        # ═══════════════════════════════════════════════════════════════
        # DECISION MODEL
        # ═══════════════════════════════════════════════════════════════
        
        # Get tasks from decision model
        tasks = FirstLayerDMM(query)
        
        if not tasks:
            return chat(query)
        
        # ═══════════════════════════════════════════════════════════════
        # PERMISSION & CLARIFICATION CHECK
        # ═══════════════════════════════════════════════════════════════
        
        try:
            from Backend.Core.permissions import get_permission_level, PermissionLevel
            from Backend.Core.context import get_context
            
            for task in tasks:
                intent = task.split()[0] if task else ""
                data = task[len(intent):].strip() if task else ""
                
                # Check permission level
                level = get_permission_level(intent)
                
                if level == PermissionLevel.DESTRUCTIVE:
                    # Need confirmation
                    ctx = get_context()
                    ctx.set_pending_action(
                        action_type="destructive",
                        intent=intent,
                        data={"target": data, "task": task},
                        requires="confirmation",
                        prompt="Are you sure?"
                    )
                    return "Are you sure?"
                
                elif level == PermissionLevel.CRITICAL:
                    ctx = get_context()
                    ctx.set_pending_action(
                        action_type="critical",
                        intent=intent,
                        data={"target": data, "task": task},
                        requires="pin",
                        prompt="This requires PIN verification."
                    )
                    return "This requires PIN verification. Please enter your PIN."
                
                # Check if clarification needed
                if context:
                    needs_clarify, prompt = context.needs_clarification(intent, data)
                    if needs_clarify:
                        context.set_pending_action(
                            action_type="clarification",
                            intent=intent,
                            data={"original": data},
                            requires="clarification",
                            prompt=prompt
                        )
                        return prompt
                        
        except Exception:
            pass
        
        # ═══════════════════════════════════════════════════════════════
        # PROCESS TASKS
        # ═══════════════════════════════════════════════════════════════
        
        responses = []
        for task in tasks:
            response = process_task(task)
            if response:
                responses.append(response)
        
        # Combine responses
        result = " ".join(responses) if responses else "I didn't understand that."
        
        # Adjust for emotion
        try:
            from Backend.Core.emotion import adjust_for_emotion
            result = adjust_for_emotion(result, emotion)
        except Exception:
            pass
        
        # Log to context
        if context:
            intent = tasks[0].split()[0] if tasks else "general"
            context.add_exchange(query, result, intent, emotion)
        
        # ═══════════════════════════════════════════════════════════════
        # PHASE 4: AUDIT LOGGING & DIALOG TRACKING
        # ═══════════════════════════════════════════════════════════════
        
        if HAS_PHASE4:
            # Log to audit trail
            intent = tasks[0].split()[0] if tasks else "general"
            target = tasks[0][len(intent):].strip() if tasks else ""
            log_action(intent, target, result[:100], permission_level="safe")
            
            # Record in dialog manager
            dialog_mgr = get_dialog_manager()
            dialog_mgr.add_turn(query, result, intent, {"target": target})
            
            # Record for reasoning engine
            record_reasoning(intent, target, result)
        
        save_response(result)
        return result
        
    except Exception as e:
        error_response = f"Error: {str(e)}"
        save_response(error_response)
        return error_response
    finally:
        update_status("idle")

def voice_interaction_loop():
    """Main voice interaction loop."""
    global is_running
    
    print("\n" + "="*60)
    print("  JARVIS - Just A Rather Very Intelligent System")
    print("  Personal AI Assistant")
    print("="*60 + "\n")
    
    # Initialize speech recognition
    print("Initializing speech recognition...")
    initialize_driver()
    
    # Greeting
    greeting = get_greeting()
    print(f"JARVIS: {greeting}")
    speak(greeting)
    
    update_status("ready")
    
    while is_running:
        try:
            # Wait for voice input
            update_status("listening")
            print("\n[Listening...]")
            
            user_input = listen(timeout=10.0)
            
            if user_input:
                print(f"\nYou: {user_input}")
                
                # Process the query
                response = process_query(user_input)
                
                print(f"\nJARVIS: {response}")
                speak(response)
            else:
                update_status("idle")
                
        except KeyboardInterrupt:
            print("\n\nInterrupted by user.")
            break
        except Exception as e:
            print(f"\nError: {e}")
            sleep(1)
    
    # Cleanup
    cleanup_stt()
    update_status("offline")

def text_interaction_loop():
    """Text-based interaction loop for testing."""
    global is_running
    
    print("\n" + "="*60)
    print("  JARVIS - Just A Rather Very Intelligent System")
    print("  Personal AI Assistant (Text Mode)")
    print("  Type 'exit' or 'quit' to end")
    print("="*60 + "\n")
    
    # Greeting
    greeting = get_greeting()
    print(f"JARVIS: {greeting}\n")
    
    while is_running:
        try:
            user_input = input("You: ").strip()
            
            if not user_input:
                continue
            
            if user_input.lower() in ['exit', 'quit', 'bye']:
                response = "Goodbye, sir. It was a pleasure assisting you."
                print(f"\nJARVIS: {response}")
                break
            
            response = process_query(user_input)
            print(f"\nJARVIS: {response}\n")
            
        except KeyboardInterrupt:
            print("\n\nInterrupted by user.")
            break
        except Exception as e:
            print(f"\nError: {e}\n")

def start_gui():
    """Start the graphical user interface."""
    from Frontend.GUI import start_jarvis_gui
    start_jarvis_gui()

def main():
    """Main entry point."""
    import argparse
    
    parser = argparse.ArgumentParser(description="JARVIS Personal AI Assistant")
    parser.add_argument('--mode', choices=['voice', 'text', 'gui'], default='gui',
                       help='Interaction mode: voice, text, or gui (default: gui)')
    parser.add_argument('--skip-health-check', action='store_true',
                       help='Skip the system health check')
    args = parser.parse_args()
    
    # Run system health check
    if not args.skip_health_check:
        try:
            from Backend.Core.health_check import require_health_check
            if not require_health_check():
                print("\nJARVIS startup aborted due to failed health checks.")
                print("Use --skip-health-check to bypass (not recommended).")
                sys.exit(1)
        except ImportError as e:
            print(f"Warning: Health check module not available: {e}")
            print("Proceeding without health check...\n")
    
    # Initialize Memory
    try:
        from Backend.Core.memory import get_memory_manager
        get_memory_manager()
    except Exception as e:
        print(f"Warning: Memory initialization failed: {e}")
    
    # ═══════════════════════════════════════════════════════════════
    # PHASE 4: INITIALIZE AUTONOMOUS MODULES
    # ═══════════════════════════════════════════════════════════════
    
    if HAS_PHASE4:
        print("Initializing Phase 4 autonomous modules...")
        try:
            # Start silent observer
            observer = get_observer()
            observer.enable()
            
            # Start window tracker
            window_tracker = get_window_tracker()
            window_tracker.start()
            
            # Start health trends tracking
            health_tracker = get_health_trends()
            health_tracker.start()
            
            print("Phase 4 modules initialized successfully.")
        except Exception as e:
            print(f"Warning: Some Phase 4 modules failed to initialize: {e}")
    
    try:
        if args.mode == 'voice':
            voice_interaction_loop()
        elif args.mode == 'text':
            text_interaction_loop()
        else:
            start_gui()
    except Exception as e:
        print(f"Error starting JARVIS: {e}")
        print("Falling back to text mode...")
        text_interaction_loop()

if __name__ == "__main__":
    main()
